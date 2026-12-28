# PostgreSQL schema at 0012_gateway

Generated from the SQLAlchemy metadata. Use Alembic for actual grants and schema creation.

```sql

CREATE TABLE insight_usage (
	request UUID NOT NULL, 
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	fingerprint VARCHAR(64) NOT NULL, 
	terms JSONB NOT NULL, 
	reserved INTEGER NOT NULL, 
	confirmed INTEGER, 
	state VARCHAR(20) NOT NULL, 
	receipt JSONB, 
	updated TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	PRIMARY KEY (request), 
	CHECK (reserved>0 AND confirmed BETWEEN 0 AND reserved), 
	CHECK (state in ('reserved','submitted','received','unknown','settled','released')), 
	UNIQUE (fingerprint)
)

;

CREATE TABLE parse_usage (
	id UUID NOT NULL, 
	owner UUID NOT NULL, 
	doc UUID NOT NULL, 
	location INTEGER NOT NULL, 
	checksum VARCHAR(64) NOT NULL, 
	provider VARCHAR(24) NOT NULL, 
	created TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	job VARCHAR(128), 
	status VARCHAR(32) NOT NULL, 
	estimated_paise INTEGER NOT NULL, 
	reserved INTEGER NOT NULL, 
	confirmed INTEGER, 
	calls JSONB NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (owner, checksum, location), 
	CONSTRAINT usage_bounds CHECK (location between 0 and 31 and reserved>0 and (confirmed is null or confirmed between 0 and reserved)), 
	CONSTRAINT payment_state CHECK (status in ('reserved','submitted','unknown','received','settled'))
)

;

CREATE TABLE users (
	id UUID NOT NULL, 
	email VARCHAR(254) NOT NULL, 
	display_name VARCHAR(80) NOT NULL, 
	password_hash VARCHAR(512) NOT NULL, 
	status VARCHAR(12) NOT NULL, 
	created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	updated_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT email_normalized CHECK (email = lower(btrim(email)) AND position('@' in email)>1), 
	CONSTRAINT name_present CHECK (length(btrim(display_name))>0), 
	CONSTRAINT valid_status CHECK (status in ('active','disabled')), 
	CONSTRAINT hash_kind CHECK (password_hash LIKE '$argon2id$%%'), 
	UNIQUE (email)
)

;

CREATE TABLE auth_sessions (
	id UUID NOT NULL, 
	user_id UUID NOT NULL, 
	token_digest BYTEA NOT NULL, 
	created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	expires_at TIMESTAMP WITH TIME ZONE NOT NULL, 
	revoked_at TIMESTAMP WITH TIME ZONE, 
	PRIMARY KEY (id), 
	CONSTRAINT positive_lifetime CHECK (expires_at > created_at), 
	CONSTRAINT digest_size CHECK (length(token_digest)=32), 
	FOREIGN KEY(user_id) REFERENCES users (id) ON DELETE CASCADE, 
	UNIQUE (token_digest)
)

;
CREATE INDEX ix_auth_sessions_expires_at ON auth_sessions (expires_at);
CREATE INDEX ix_auth_sessions_user_id ON auth_sessions (user_id);

CREATE TABLE library_books (
	id UUID NOT NULL, 
	owner_id UUID NOT NULL, 
	title VARCHAR(240) NOT NULL, 
	origin VARCHAR(16) NOT NULL, 
	record VARCHAR(20), 
	isbn VARCHAR(13), 
	pages INTEGER, 
	details JSONB NOT NULL, 
	created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT owner_isbn UNIQUE (owner_id, isbn), 
	CONSTRAINT book_owner_identity UNIQUE (owner_id, id), 
	CONSTRAINT owner_record UNIQUE (owner_id, origin, record), 
	CONSTRAINT source_identity CHECK (origin='manual' AND record IS NULL OR origin='openlibrary' AND record IS NOT NULL AND record ~ '^OL[0-9]{1,15}M$'), 
	CONSTRAINT isbn_shape CHECK (isbn IS NULL OR isbn ~ '^97[89][0-9]{10}$'), 
	CONSTRAINT page_bound CHECK (pages BETWEEN 1 AND 100000), 
	CONSTRAINT book_data CHECK (length(btrim(title))>0 AND jsonb_typeof(details)='object'), 
	FOREIGN KEY(owner_id) REFERENCES users (id) ON DELETE CASCADE
)

;
CREATE INDEX library_order ON library_books (owner_id, created_at, id);

CREATE TABLE plan_versions (
	id UUID NOT NULL, 
	owner UUID NOT NULL, 
	sequence INTEGER NOT NULL, 
	previous UUID, 
	start DATE NOT NULL, 
	created TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	inputs JSONB NOT NULL, 
	result JSONB NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (owner, id), 
	UNIQUE (owner, sequence), 
	UNIQUE (owner, previous), 
	FOREIGN KEY(owner, previous) REFERENCES plan_versions (owner, id), 
	CHECK (sequence>0 AND ((sequence=1)=(previous IS NULL)) AND previous IS DISTINCT FROM id), 
	CHECK (result->>'status'='feasible' AND result->>'validated'='true' AND jsonb_array_length(result->'slots')<=2928), 
	FOREIGN KEY(owner) REFERENCES users (id)
)

;

CREATE TABLE workflow_audit (
	owner UUID NOT NULL, 
	id UUID NOT NULL, 
	signature VARCHAR(64) NOT NULL, 
	receipt JSONB NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	PRIMARY KEY (owner, id), 
	CHECK (length(signature)=64 and receipt ? 'decision'), 
	FOREIGN KEY(owner) REFERENCES users (id)
)

;
CREATE INDEX audit_rate ON workflow_audit (owner, at);

CREATE TABLE book_insights (
	book UUID NOT NULL, 
	owner UUID NOT NULL, 
	settings JSONB NOT NULL, 
	fingerprint VARCHAR(64) NOT NULL, 
	result JSONB NOT NULL, 
	updated TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	PRIMARY KEY (book), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id) ON DELETE CASCADE
)

;

CREATE TABLE documents (
	id UUID NOT NULL, 
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	name VARCHAR(120) NOT NULL, 
	kind VARCHAR(8) NOT NULL, 
	checksum VARCHAR(64) NOT NULL, 
	original BYTEA NOT NULL, 
	size INTEGER NOT NULL, 
	created TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	version INTEGER DEFAULT '1' NOT NULL, 
	state VARCHAR(24) NOT NULL, 
	started TIMESTAMP WITH TIME ZONE, 
	attempt INTEGER DEFAULT '0' NOT NULL, 
	report JSONB, 
	issue VARCHAR(200), 
	PRIMARY KEY (id), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id) ON DELETE CASCADE, 
	UNIQUE (owner, book, checksum), 
	UNIQUE (owner, id), 
	CONSTRAINT artifact_integrity CHECK (size between 1 and 5242880 AND size=octet_length(original) AND checksum=encode(sha256(original),'hex')), 
	CONSTRAINT artifact_format CHECK (kind in ('pdf','epub','png','jpeg') and version>0 AND attempt between 0 and 3), 
	CONSTRAINT job_state CHECK (state in ('queued','running','failed','cancelled','review','complete','confirm')), 
	CONSTRAINT unit_count CHECK (state not in ('complete','review','confirm') OR (report is not null and report ? 'units' and jsonb_array_length(report->'units') between 1 and 32))
)

;
CREATE INDEX queue_order ON documents (state, created);

CREATE TABLE plan_books (
	owner UUID NOT NULL, 
	version UUID NOT NULL, 
	book UUID NOT NULL, 
	first DATE NOT NULL, 
	last DATE NOT NULL, 
	remaining INTEGER NOT NULL, 
	seconds INTEGER NOT NULL, 
	PRIMARY KEY (version, book), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	FOREIGN KEY(owner, version) REFERENCES plan_versions (owner, id), 
	CHECK (first<=last AND remaining>=0 AND seconds>0)
)

;

CREATE TABLE reading_events (
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	stamp VARCHAR(64) NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	id UUID NOT NULL, 
	document UUID, 
	first INTEGER NOT NULL, 
	last INTEGER NOT NULL, 
	payload JSONB NOT NULL, 
	undo UUID, 
	PRIMARY KEY (id), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	CHECK (length(stamp)=64), 
	CHECK (first>=1 and last>=first and last<=100000 and id is distinct from undo), 
	UNIQUE (owner, book, id), 
	FOREIGN KEY(owner, book, undo) REFERENCES reading_events (owner, book, id), 
	UNIQUE (undo)
)

;
CREATE INDEX reader_order ON reading_events (owner, book, at);

CREATE TABLE study_sessions (
	id UUID NOT NULL, 
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	revision INTEGER NOT NULL, 
	created TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	updated TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	mode VARCHAR(8) NOT NULL, 
	state VARCHAR(12) NOT NULL, 
	timeline JSONB NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (revision>0), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	UNIQUE (owner, book, id), 
	CHECK (mode in ('physical','digital') and state in ('active','paused','ended','cancelled'))
)

;
CREATE UNIQUE INDEX one_live_session ON study_sessions (owner) WHERE state='active';

CREATE TABLE annotations (
	id UUID NOT NULL, 
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	revision INTEGER NOT NULL, 
	created TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	updated TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	session UUID, 
	anchor JSONB NOT NULL, 
	body TEXT NOT NULL, 
	concept VARCHAR(80) NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (revision>0), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	FOREIGN KEY(owner, book, session) REFERENCES study_sessions (owner, book, id), 
	CHECK (length(body)<=4000)
)

;
CREATE INDEX annotation_book ON annotations (owner, book, created);

CREATE TABLE knowledge_maps (
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	document UUID NOT NULL, 
	stamp VARCHAR(64) NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	payload JSONB NOT NULL, 
	PRIMARY KEY (owner, book, document), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	FOREIGN KEY(owner, document) REFERENCES documents (owner, id) ON DELETE CASCADE, 
	CHECK (length(stamp)=64 AND payload ? 'nodes' AND payload ? 'edges')
)

;

CREATE TABLE quiz_attempts (
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	question VARCHAR(64) NOT NULL, 
	document UUID NOT NULL, 
	stamp VARCHAR(64) NOT NULL, 
	result JSONB NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	PRIMARY KEY (owner, book, question), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	FOREIGN KEY(owner, document) REFERENCES documents (owner, id) ON DELETE CASCADE, 
	CHECK (length(question)=64 AND length(stamp)=64 AND result ? 'response')
)

;
CREATE INDEX quiz_history ON quiz_attempts (owner, book, document, at);

CREATE TABLE reading_positions (
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	stamp VARCHAR(64) NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
	document UUID NOT NULL, 
	unit INTEGER NOT NULL, 
	block INTEGER NOT NULL, 
	revision INTEGER NOT NULL, 
	PRIMARY KEY (document), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	CHECK (length(stamp)=64), 
	CHECK (unit between 1 and 32 and block>=0 and revision>0), 
	FOREIGN KEY(owner, document) REFERENCES documents (owner, id) ON DELETE CASCADE
)

;

CREATE TABLE review_events (
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	document UUID NOT NULL, 
	stamp VARCHAR(64) NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	id UUID NOT NULL, 
	term VARCHAR(350) NOT NULL, 
	evidence JSONB NOT NULL, 
	PRIMARY KEY (owner, book, document, id), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	FOREIGN KEY(owner, document) REFERENCES documents (owner, id) ON DELETE CASCADE, 
	CHECK (length(stamp)=64 AND evidence ? 'after'), 
	UNIQUE (id)
)

;

CREATE TABLE teachbacks (
	owner UUID NOT NULL, 
	book UUID NOT NULL, 
	question VARCHAR(64) NOT NULL, 
	document UUID NOT NULL, 
	stamp VARCHAR(64) NOT NULL, 
	result JSONB NOT NULL, 
	at TIMESTAMP WITH TIME ZONE DEFAULT clock_timestamp() NOT NULL, 
	PRIMARY KEY (owner, book, question), 
	FOREIGN KEY(owner, book) REFERENCES library_books (owner_id, id), 
	FOREIGN KEY(owner, document) REFERENCES documents (owner, id) ON DELETE CASCADE, 
	CHECK (length(question)=64 AND length(stamp)=64 AND result ? 'response')
)

;
CREATE INDEX practice_history ON teachbacks (owner, book, document, at);
```
