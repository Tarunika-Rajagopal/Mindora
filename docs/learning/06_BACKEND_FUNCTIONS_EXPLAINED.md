# Python code eppadi padikkanum?

Button click pannina udane ella functions-um odadhu. Mudhala request route, aduthu permission, apram business rule, kadaisila response. Indha index-la caller-na endha function indha name-a call pannudhu-nu static clue. Same name vera file-layum irukkalaam. Decorator HTTP method irundha adhu direct route. Input column-la self-na current object, db-na database connection, q-na validated request. Logic column-la source-la theriyura call names, guard illa calculation irukkum. Return-la truncated expression irundha source line-la full expression paaru. None return aanaalum DB write nadakkalaam.

## Moonu code journeys

1. Login-la routes.login credentials vaangum. identity.login account find panni password hash verify pannum. Browser-ku session cookie, server-la token digest. Adutha request-la routes.current principal check pannum. Vera owner book ID kudutha owner query fail aagum.
2. Answer-ku tutor.ask -> corpus -> retrieve -> retrieval.rank. Read scope-ku veliya irukkura passages first-e remove aagum. Answer text-ai source sentence-oda compare pannalaam. Details chapter 07.
3. Daily plan-ku planner/api.preview draft-a calculate pannum. Allocation candidate-a validator check pannum. confirm signature, expiry, revision check pannina apram thaan version save. Preview mattum pannina plan active aagaadhu.

## Function index

### backend/alembic/versions/0001_identity.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0001_identity.py|schema structure define/change pannum|migration run|target, role|op.create_table -> sa.Column -> sa.String -> sa.DateTime -> sa.func.now|side effect / None|schema version|
|downgrade L67|0001_identity.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0002_library.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L11|0002_library.py|schema structure define/change pannum|migration run|target, role|op.create_table -> sa.Column -> sa.ForeignKey -> sa.String -> sa.DateTime|side effect / None|schema version|
|downgrade L53|0002_library.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0003_documents.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L12|0003_documents.py|schema structure define/change pannum|migration run|target, role|op.create_unique_constraint -> op.get_bind -> sa.MetaData -> sa.Table -> sa.Column|side effect / None|schema version|
|downgrade L32|0003_documents.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table -> op.drop_constraint|side effect / None|schema version|

### backend/alembic/versions/0004_insights.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0004_insights.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> op.get_bind -> tables|side effect / None|schema version|
|downgrade L27|0004_insights.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0005_planner.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0005_planner.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> op.get_bind -> bind.dialect.identifier_preparer....|side effect / None|schema version|
|downgrade L23|0005_planner.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0006_reading.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0006_reading.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> op.get_bind -> tables|side effect / None|schema version|
|downgrade L24|0006_reading.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0007_study.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0007_study.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> tables -> t.create|side effect / None|schema version|
|downgrade L26|0007_study.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0008_quiz.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0008_quiz.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L19|0008_quiz.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0009_memory.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0009_memory.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L19|0009_memory.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0010_graph.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0010_graph.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L21|0010_graph.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0011_practice.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0011_practice.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L19|0011_practice.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0012_gateway.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0012_gateway.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L18|0012_gateway.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/catalog/api.py -> edition lookup

Classes / data types -> Choice

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|catalog L27|api.py|edition lookup -> catalog|edition lookup flow|request|direct result|request.app.state.catalog|edition lookup|
|search L35|api.py|edition lookup -> search|router.post('/books/search')|query, principal, engine|engine.search|Results|edition lookup|
|select_book L40|api.py|edition lookup -> select book|router.post('/library/books', status_code=201)|choice, principal, db, engine|library.add -> engine.resolve|View|edition lookup|
|manual L46|api.py|edition lookup -> manual|router.post('/library/books/manual', status_code=201)|data, principal, db|library.add -> library.manual_entry|View|edition lookup|
|books L51|api.py|edition lookup -> books|router.get('/library/books')|principal, db|library.listing|list[View]|edition lookup|
|more L56|api.py|edition lookup -> more|router.get('/library/books/page/{page}')|page, principal, db|Path -> library.listing|list[View]|edition lookup|
|book L63|api.py|edition lookup -> book|router.get('/library/books/{key}')|key, principal, db|library.get|View|edition lookup|

### backend/catalog/domain.py -> edition lookup

Classes / data types -> Input, Query, Manual, Edition, View

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|normalized L40|domain.py|consistent format-ku maathum|rank, score|value|' '.join -> unicodedata.normalize('NFKC', val? -> unicodedata.normalize|' '.join(unicodedata.normalize('NFKC', value or '').casefold().split())|edition lookup|
|isbn_pair L44|domain.py|edition lookup -> isbn pair|clean, view|value|guard not isinstance(value, str) or len(value) > 32 or (not r? -> isinstance -> len -> re.fullmatch -> ValueError -> value.replace(' ', '').replace('-...|str(-sum((int(c) * (1 + 2 * (i % 2)) for i, c in enumerate(body))) % 10) / (body + ('X' if check == ...|edition lookup|
|isbn_pair.check13 L53|domain.py|edition lookup -> check13|isbn_pair|body|str -> sum -> int -> enumerate|str(-sum((int(c) * (1 + 2 * (i % 2)) for i, c in enumerate(body))) % 10)|edition lookup|
|Input.clean L76|domain.py|consistent format-ku maathum|edition lookup flow|cls, v|isbn_pair|isbn_pair(v)[1] if v is not None else None|edition lookup|
|Query.check L88|domain.py|input correct-aa irukka check pannum|edition lookup flow|self|guard self.isbn and self.page != 1 -> ValueError -> sum -> map|self|edition lookup|
|Manual.valid_date L109|domain.py|edition lookup -> valid date|edition lookup flow|cls, v|guard v is not None -> re.fullmatch -> ValueError -> date.fromisoformat -> v.count|v|edition lookup|
|Edition.source L131|domain.py|edition lookup -> source|edition lookup flow|self|guard self.origin == 'manual' -> ValueError -> re.fullmatch|self|edition lookup|
|view L153|domain.py|edition lookup -> view|edition lookup flow|item, uid|guard item.origin == 'openlibrary' -> View -> item.model_dump -> isbn_pair -> item.published.count|View(**item.model_dump(), id=uid, source_url=url, isbn10=isbn_pair(item.isbn)[0] if item.isbn else N...|edition lookup|
|rank L173|domain.py|match quality evaluate pannum|edition lookup flow|query, items|guard other == item or not (item.isbn and item.isbn == other.? -> normalized -> int -> bool -> any -> SequenceMatcher(None, title, valu...|(int(bool(query.isbn and query.isbn == item.isbn)), int(bool(title and title == value)), int(bool(au...|edition lookup|
|rank.score L174|domain.py|match quality evaluate pannum|edition lookup flow|item|normalized -> int -> bool -> any -> SequenceMatcher(None, title, valu...|(int(bool(query.isbn and query.isbn == item.isbn)), int(bool(title and title == value)), int(bool(au...|edition lookup|

### backend/catalog/library.py -> edition lookup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|manual_entry L12|library.py|edition lookup -> manual entry|edition lookup flow|data|Edition -> data.model_dump -> datetime.now|Edition(**data.model_dump(), origin='manual', retrieved=datetime.now(UTC))|edition lookup|
|saved L16|library.py|edition lookup -> saved|add, get, listing|row|Edition -> view|view(item, row.id)|edition lookup|
|add L28|library.py|validated result save pannum|edition lookup flow|db, owner, item|guard row is None -> db.scalar -> insert(LibraryBook).values(owner_? -> insert(LibraryBook).values -> insert -> item.model_dump|saved(row)|edition lookup|
|own L49|library.py|identity illa access scope check pannum|get, listing|owner|select(LibraryBook).where -> select|select(LibraryBook).where(LibraryBook.owner_id == owner)|edition lookup|
|get L53|library.py|related data edukkum|edition lookup flow|db, owner, key|guard row is None -> db.scalar -> own(owner).where -> own -> Rejection -> saved|saved(row)|edition lookup|
|listing L60|library.py|related data edukkum|edition lookup flow|db, owner, page|db.scalars -> own(owner).order_by(LibraryBook.c? -> own(owner).order_by -> own -> LibraryBook.created_at.desc|[saved(r) for r in rows]|edition lookup|

### backend/catalog/providers.py -> edition lookup

Classes / data types -> Failure, Provider, OpenLibrary, GoogleBooks

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Failure.__init__ L32|providers.py|edition lookup -> init|edition lookup flow|self, reason, delay|direct result|side effect / None|edition lookup|
|Provider.search L40|providers.py|edition lookup -> search|edition lookup flow|self, query|direct result|list[Edition]|edition lookup|
|retry_after L43|providers.py|edition lookup -> retry after|fetch|value|max -> int -> (parsedate_to_datetime(value) - d? -> parsedate_to_datetime -> datetime.now|max(1, int(value)) / 60|edition lookup|
|fetch L55|providers.py|edition lookup -> fetch|search, search|url, params, headers, transport|guard url not in (GOOGLE, OL + '/api/books', OL + '/search.js? -> re.fullmatch -> Failure -> monotonic -> logging.getLogger(name).setLevel -> logging.getLogger|obj|edition lookup|
|values L117|providers.py|edition lookup -> values|strings, ol_edition|raw|isinstance|raw if isinstance(raw, list) else [] if raw is None else [raw]|edition lookup|
|strings L121|providers.py|edition lookup -> strings|first, ol_edition, parse_open|raw|guard isinstance(v, dict) -> values -> isinstance -> v.get -> v.strip -> v.isprintable|tuple(dict.fromkeys(output))[:12]|edition lookup|
|first L131|providers.py|edition lookup -> first|observation, ol_edition, search|raw|next -> iter -> strings|next(iter(strings(raw)), None)|edition lookup|
|number L135|providers.py|edition lookup -> number|ol_edition, search|value, maximum|type|value if type(value) is int and 0 &lt; value &lt;= maximum else None|edition lookup|
|observation L139|providers.py|edition lookup -> observation|ol_edition, search|origin, record, title, ids, published, language|guard len(valid) > 1 -> set -> valid.add -> isbn_pair -> issues.append -> len|Edition(origin=origin, record=record, title=title, retrieved=datetime.now(UTC), isbn=next(iter(valid...|edition lookup|
|ol_edition L179|providers.py|edition lookup -> ol edition|parse_open|raw, work, authors|guard not key -> raw.get -> first -> raw.get('identifiers', {}).get -> re.fullmatch -> str|observation('openlibrary', key.removeprefix('/books/'), raw.get('title'), ids, raw.get('publish_date...|edition lookup|
|parse_open L215|providers.py|edition lookup -> parse open|search|obj, q|guard q.isbn -> obj.get -> isinstance -> Failure -> str(doc.get('key', '')).removepre? -> str|[] / out|edition lookup|
|OpenLibrary.__init__ L256|providers.py|edition lookup -> init|edition lookup flow|self, contact, transport|guard contact and re.fullmatch('[\\w.+-]+@[\\w.-]+', contact,? -> re.fullmatch|side effect / None|edition lookup|
|OpenLibrary.search L262|providers.py|edition lookup -> search|edition lookup flow|self, q|guard q.isbn -> fetch -> parse_open|parse_open(obj, q)|edition lookup|
|GoogleBooks.__init__ L289|providers.py|edition lookup -> init|edition lookup flow|self, key, transport|direct result|side effect / None|edition lookup|
|GoogleBooks.search L293|providers.py|edition lookup -> search|edition lookup flow|self, q|guard not self.key or q.work -> Failure -> ' '.join -> fetch -> obj.get -> isinstance|[] / out|edition lookup|

### backend/catalog/search.py -> edition lookup

Classes / data types -> Results, Search

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Search.__init__ L23|search.py|edition lookup -> init|edition lookup flow|self, providers, ttl, clock|tuple -> Lock -> OrderedDict -> Counter|side effect / None|edition lookup|
|Search.limit L35|search.py|request limit check pannum|search|self, owner|guard n >= 30 or len(self.buckets) >= 4096 -> self.clock -> self.buckets.items -> self.buckets.get -> len -> Rejection|side effect / None|edition lookup|
|Search.lookup L46|search.py|related data edukkum|search|self, provider, q, owner|guard key in self.cache -> sha256(repr((owner, normalized(q.? -> sha256 -> repr((owner, normalized(q.title),? -> repr -> normalized|(items, True) / (items, False)|edition lookup|
|Search.search L92|search.py|edition lookup -> search|lookup|self, owner, q|guard hit -> self.limit -> self.lookup -> data.extend -> cached.append -> issues.values|Results(items=results, issues=issues, cached=cached)|edition lookup|
|Search.resolve L129|search.py|edition lookup -> resolve|edition lookup flow|self, owner, key|guard record and record[0] == owner and (record[1] > self.clo? -> self.tickets.get -> self.clock -> Rejection|record[2]|edition lookup|

### backend/config.py -> app settings

Classes / data types -> Settings

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Settings.secure L23|config.py|app settings -> secure|app settings flow|self|direct result|self.environment == 'production'|app settings|
|Settings.cookie L27|config.py|app settings -> cookie|app settings flow|self|direct result|'__Host-biblion' if self.secure else 'biblion_local'|app settings|
|Settings.validate_boundary L31|config.py|input correct-aa irukka check pannum|app settings flow|self|guard not self.secure -> ValueError -> urlsplit -> make_url -> self.database.get_secret_value -> url.query.get|self / self|app settings|
|Settings.url L63|config.py|app settings -> url|app settings flow|self|guard self.database -> make_url -> self.database.get_secret_value -> local_url|make_url(self.database.get_secret_value()) / local_url('test' if self.environment == 'test' else 'de...|app settings|
|Settings.load L69|config.py|related data edukkum|app settings flow|cls|cls -> os.getenv|cls(metadata_ttl=os.getenv('METADATA_CACHE_SECONDS', '300'), open_library_contact=os.getenv('OPEN_LI...|app settings|

### backend/contracts.py -> input safety

Classes / data types -> Credentials, Registration, Logout, Account, Status, Error, Rejection

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Credentials.safe_size L22|contracts.py|input correct-aa irukka check pannum|input safety flow|cls, value|guard not raw.strip() or len(raw.encode()) > 1024 -> value.get_secret_value -> raw.strip -> len -> raw.encode -> ValueError|value|input safety|
|Credentials.normalize L30|contracts.py|consistent format-ku maathum|input safety flow|cls, value|guard len(email) > 254 -> value.lower -> len -> ValueError|email|input safety|
|Rejection.__init__ L71|contracts.py|input safety -> init|input safety flow|self, status, code, message|direct result|side effect / None|input safety|

### backend/dashboard.py -> report cards

Classes / data types -> Selection

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|totals L27|dashboard.py|records-la irundhu display data calculate pannum|summary|claims|len -> sum|{'days': len({c['day'] for c in claims}), 'seconds': sum((c['duration'] for c in claims))}|report cards|
|summary L34|dashboard.py|records-la irundhu display data calculate pannum|dashboard|db, user, book, slots, now|guard not s['coverage']['unique'] -> library -> status -> eligibility -> journey -> now.date|(t.c.owner == owner) & (t.c.book == book) / {'id': book, 'title': b.title, 'gapDays': state.pop('day...|report cards|
|summary.scoped L40|dashboard.py|report cards -> scoped|summary, log|t|direct result|(t.c.owner == owner) & (t.c.book == book)|report cards|
|summary.log L58|dashboard.py|report cards -> log|summary|t, fields|r.get -> db.execute -> select(t.c.at, t.c.result).where(? -> t.c.at.desc -> select(t.c.at, t.c.result).where|[{'at': at, **{k: r.get(k) for k in fields}} for at, r in db.execute(select(t.c.at, t.c.result).wher...|report cards|
|dashboard L122|dashboard.py|report cards -> dashboard|router.post('/dashboard')|q, user, db|lock -> latest -> datetime.now -> summary -> dict.fromkeys|dict|report cards|

### backend/database.py -> DB connection

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|pool L6|database.py|DB connection -> pool|DB connection flow|url|create_engine|create_engine(url, pool_size=5, max_overflow=5, pool_timeout=4, pool_pre_ping=True, hide_parameters=...|DB connection|
|transaction L21|database.py|DB connection -> transaction|DB connection flow|request|Session -> db.begin|side effect / None|DB connection|

### backend/gateway.py -> next action

Classes / data types -> Intent

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|dispatch L34|gateway.py|allowed next action choose pannum|workflow|book, q, user, db, stats|guard not items or (q.ref and (not any((i['ref'] == q.ref for? -> Scope -> q.model_dump -> facts -> any -> Rejection|('graph', 'Graph refreshed. Open Personal knowledge graph.') / ('reading', 'Continue reading at your...|next action|
|workflow L72|gateway.py|next action -> workflow|router.post('/workflow')|book, q, user, db, response|guard previous -> monotonic -> lock -> digest -> q.model_dump -> db.execute(select(audit).where(au...|dict|next action|
|health L147|gateway.py|next action -> health|router.get('/workflow/health')|book, user, db|library -> snapshot().items -> snapshot|dict|next action|

### backend/gateway_schema.py -> next action

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|gateway_schema.py|schema structure define/change pannum|next action flow|meta|sa.Table -> c -> sa.ForeignKey -> sa.String -> sa.DateTime|sa.Table('workflow_audit', meta, c('owner', sa.Uuid, sa.ForeignKey('users.id'), primary_key=True), c...|next action|

### backend/graph.py -> concept map

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|norm L35|graph.py|consistent format-ku maathum|match, link, annotations|s|unicodedata.normalize('NFKC', s).? -> unicodedata.normalize|unicodedata.normalize('NFKC', s).strip().casefold()|concept map|
|match L39|graph.py|match quality evaluate pannum|link, extend, add|a, b|guard a['kind'] != b['kind'] or a['book'] == b['book'] -> norm -> ALIASES.get|'compare definitions' / 'possible synonym'|concept map|
|link L55|graph.py|concept map -> link|extend, graph|g, s, t, verb, evidence, fiction|guard s == t or s not in g or t not in g or g.has_edge(s, t, -> ? g.has_edge -> match -> len -> any -> NEEDS.fullmatch|False / True|concept map|
|prereqs L106|graph.py|concept dependencies check pannum|link, graph|g|nx.DiGraph -> d.add_nodes_from -> d.add_edges_from -> g.edges|d|concept map|
|annotations L113|graph.py|concept map -> annotations|extend, add|rows, item, term|guard a['kind'] == 'bookmark' or any((a[k] != item[k] for k i? -> any -> re.search -> norm -> re.escape -> result.append|result[:10]|concept map|
|extend L128|graph.py|concept map -> extend|graph|g, db, owner, book, q, now|guard ident in g or added >= 40 -> library -> facts -> project -> history -> story|digest([owner, book, q.stamp, kind, norm(term)])|concept map|
|extend.key L140|graph.py|concept map -> key|extend, add|term, kind|digest -> norm|digest([owner, book, q.stamp, kind, norm(term)])|concept map|
|extend.add L145|graph.py|validated result save pannum|extend, graph|term, item, kind, card|guard ident in g or added >= 40 -> key -> card.get -> re.match -> re.escape -> g.add_node|side effect / None|concept map|
|graph L203|graph.py|concept map -> graph|router.post('/graph')|book, q, user, db|guard row.book in seen -> lock -> datetime.now -> nx.MultiDiGraph -> extend -> db.execute|result|concept map|

### backend/graph_schema.py -> concept map

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|graph_schema.py|schema structure define/change pannum|concept map flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('knowledge_maps', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_k...|concept map|

### backend/identity.py -> login session

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|register L13|identity.py|account create pannum|login session flow|db, security, data|security.hasher.hash -> data.password.get_secret_value -> db.execute -> insert(User).values(email=data.em? -> insert(User).values|side effect / None|login session|
|login L23|identity.py|identity illa access scope check pannum|login session flow|db, security, data, previous, lifetime|guard not valid or not user or user.status != 'active' -> repository.by_email -> security.verify -> data.password.get_secret_value -> Rejection -> repository.revoke|(user, token)|login session|
|authenticate L44|identity.py|identity illa access scope check pannum|login session flow|db, token|guard not match -> repository.principal -> digest -> re.fullmatch -> Rejection|match|login session|
|logout L55|identity.py|session close pannum|login session flow|db, principal|repository.revoke|side effect / None|login session|

### backend/ingestion/akshar.py -> upload extraction

Classes / data types -> Policy

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Policy.load L32|akshar.py|related data edukkum|submit|cls|os.getenv -> re.fullmatch -> int -> cls -> os.getenv('SARVAM_API_KEY', '').s...|int(raw) if re.fullmatch('[0-9]{1,7}', raw) else 0 / cls(os.getenv('AKSHAR_SPENDING') == 'explicitly...|upload extraction|
|Policy.load.amount L33|akshar.py|upload extraction -> amount|load|k|os.getenv -> re.fullmatch -> int|int(raw) if re.fullmatch('[0-9]{1,7}', raw) else 0|upload extraction|
|Policy.check L52|akshar.py|input correct-aa irukka check pannum|reserve, execute, submit|self|guard not self.approved -> Rejection -> min|min(self.stage, 90, self.group_left, 650, self.development_left, self.balance - 450)|upload extraction|
|reserve L75|akshar.py|call-ku mun cost othukkum|submit|engine, row, index, policy|guard prior -> policy.check -> engine.begin -> conn.execute -> select -> func.pg_advisory_xact_lock|prior / conn.execute(ledger.insert().values(id=uuid4(), owner=row.owner, doc=row.id, location=index,...|upload extraction|
|reconcile L142|akshar.py|usage state update pannum|upload extraction flow|engine, operation, confirmed|engine.begin -> conn.execute -> select -> func.pg_advisory_xact_lock -> conn.execute(select(ledger).where...|side effect / None|upload extraction|
|decode L161|akshar.py|upload extraction -> decode|execute|payload|require -> payload.get -> len -> doc.get -> page.get|observation('parse', 'Sarvam Document AI v1', result, provider_page=1)|upload extraction|
|clean_label L200|akshar.py|upload extraction -> clean label|decode|value|isinstance -> re.fullmatch|value if isinstance(value, str) and re.fullmatch('[a-zA-Z0-9_-]{1,60}', value) else 'unknown'|upload extraction|
|execute L208|akshar.py|upload extraction -> execute|reserve, reconcile, save|engine, op, policy, content, transport, wait|guard policy.check() &lt; op.reserved or op.status not in ('r? -> policy.check -> Rejection -> monotonic -> engine.begin -> conn.execute|json.loads(body) / obs|upload extraction|
|execute.save L219|akshar.py|validated result save pannum|execute|...|engine.begin -> conn.execute -> update(ledger).where(ledger.c.id -> ? update(ledger).where -> update|side effect / None|upload extraction|
|execute.request L223|akshar.py|upload extraction -> request|execute|kind, path|require -> monotonic -> engine.begin -> conn.scalar -> select(ledger.c.calls).where(ledg...|json.loads(body)|upload extraction|
|submit L290|akshar.py|validated result save pannum|upload extraction flow|engine, row, index, consent, policy, transport, wait|guard not consent -> Rejection -> Policy.load -> policy.check -> base64.b64decode -> run|{'state': 'review'}|upload extraction|

### backend/ingestion/api.py -> upload extraction

Classes / data types -> Summary, Preview, Action

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|check_book L51|api.py|input correct-aa irukka check pannum|upload, listing|db, owner, book|guard not db.scalar(select(LibraryBook.id).where(LibraryBook.? -> db.scalar -> select(LibraryBook.id).where -> select -> Rejection|side effect / None|upload extraction|
|owned L60|api.py|identity illa access scope check pannum|detail, original, change|db, owner, doc, lock|guard not row -> select(d).where -> select -> db.execute(q.with_for_update() if? -> db.execute -> q.with_for_update|row|upload extraction|
|summary L68|api.py|records-la irundhu display data calculate pannum|upload, listing, detail|row|Summary.model_validate|Summary.model_validate(row, from_attributes=True)|upload extraction|
|validate L72|api.py|input correct-aa irukka check pannum|upload|name, mime, data|guard not name or len(name) > 120 or re.search('[\\\\/:"*?&lt? -> len -> re.search -> Rejection -> name.rpartition('.')[2].lower -> name.rpartition|(kind, re.sub('[^\\w .()-]', '_', name))|upload extraction|
|upload L92|api.py|upload extraction -> upload|router.post(BOOK, status_code=202)|book, principal, db, file, permission|guard permission != 'local' -> File -> Form -> check_book -> Rejection -> file.file.read|Summary|upload extraction|
|listing L142|api.py|related data edukkum|router.get(BOOK)|book, principal, db|check_book -> summary -> db.execute -> select(*(d.c[k] for k in Summary.? -> select|list[Summary]|upload extraction|
|detail L156|api.py|related data edukkum|router.get(DOC)|doc, principal, db|owned -> report.get -> units.append -> u.get -> Preview|Preview|upload extraction|
|original L189|api.py|upload extraction -> original|router.get(DOC + '/original')|doc, principal, db|owned -> Response|Response(row.original, media_type='application/octet-stream', headers={'Content-Disposition': f'atta...|upload extraction|
|change L210|api.py|upload extraction -> change|router.post(DOC)|doc, data, principal, db, request|guard data.action == 'remove' -> owned -> db.execute -> delete(d).where -> delete -> any|dict|upload extraction|

### backend/ingestion/epub.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|safe L11|epub.py|input correct-aa irukka check pannum|parse, tree|path|require -> len -> path.startswith -> any -> set|path|upload extraction|
|tag L23|epub.py|upload extraction -> tag|parse, visit|node|node.tag.split('}')[-1].lower -> node.tag.split|node.tag.split('}')[-1].lower()|upload extraction|
|parse L27|epub.py|upload extraction -> parse|upload extraction flow|data|guard kind in ('script', 'style', 'iframe', 'object', 'embed'? -> ZipFile -> BytesIO -> archive.infolist -> require -> len|root / ({'title': title, 'manifest': manifest, **metadata}, units)|upload extraction|
|parse.tree L57|epub.py|upload extraction -> tree|parse|path|archive.read -> safe -> require -> len -> xml.fromstring|root|upload extraction|
|parse.visit L99|epub.py|upload extraction -> visit|parse|node, depth, blocks, flags, links|guard kind in ('script', 'style', 'iframe', 'object', 'embed'? -> require -> tag -> flags.add -> node.get -> target.startswith|side effect / None|upload extraction|

### backend/ingestion/extract.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|engine L22|extract.py|upload extraction -> engine|ocr|...|Path -> require -> sha256(path.read_bytes()).hexdige? -> sha256 -> path.read_bytes|rapidocr.RapidOCR(params=params)|upload extraction|
|ocr L59|extract.py|image-la text recognize pannum|photo, pdf_pages|image, steps|guard max(image.size) > 1800 -> image.convert -> max -> image.thumbnail -> steps.append -> ImageStat.Stat|observation('ocr', 'RapidOCR 3.10.1 PP-OCRv6 small CPU', blocks, preprocessing=steps, pixels=image.s...|upload extraction|
|photo L87|extract.py|upload extraction -> photo|process|data, kind, inspect|guard inspect -> Image.open -> BytesIO -> kind.upper -> require -> max|({}, [], 1) / ({}, [unit(0, 'scan:1', [obs], 'photograph')], 1)|upload extraction|
|pdf_pages L107|extract.py|upload extraction -> pdf pages|process, reader_page|data, inspect|guard inspect -> pdf.TOOLS.mupdf_display_errors -> pdf.TOOLS.mupdf_display_warnings -> require -> pdf.open -> doc.metadata.get|(meta, units, len(doc))|upload extraction|
|process L206|extract.py|upload extraction -> process|upload extraction flow|data, kind, inspect|guard kind == 'epub' -> require -> len -> parse -> pdf_pages -> photo|{'title': meta.get('title', ''), 'count': count} / result|upload extraction|
|single_page L229|extract.py|upload extraction -> single page|upload extraction flow|data, kind, index|guard kind == 'pdf' -> pdf.open -> min -> max -> p.get_pixmap -> pdf.Matrix|{'pdf': base64.b64encode(out.getvalue()).decode()}|upload extraction|
|reader_page L252|extract.py|upload extraction -> reader page|upload extraction flow|data, index|pdf_pages -> require -> pdf.open -> min -> max|{'count': count, 'png': base64.b64encode(image.tobytes('png')).decode()}|upload extraction|

### backend/ingestion/quality.py -> upload extraction

Classes / data types -> Invalid

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|require L11|quality.py|upload extraction -> require|clean, observation, validate|condition, message|guard not condition -> Invalid|side effect / None|upload extraction|
|clean L16|quality.py|consistent format-ku maathum|observation|text|require -> isinstance -> len -> text.replace|text.replace('\x00', '�')|upload extraction|
|observation L24|quality.py|upload extraction -> observation|upload extraction flow|method, version, blocks|guard sum((c.isalnum() for c in raw)) &lt; 8 -> require -> len -> enumerate -> clean -> '\n'.join|dict(method=method, engine=version, raw=raw, normalized=normalized, blocks=blocks, issues=issues, in...|upload extraction|
|unit L61|quality.py|upload extraction -> unit|upload extraction flow|index, location, evidence, reason, flags|guard len(evidence) > 1 and evidence[0]['raw'].strip() and (e? -> list -> len -> evidence[0]['raw'].strip -> evidence[0]['normalized'].strip -> chosen['normalized']....|dict(index=index, location=location, evidence=evidence, selected=len(evidence) - 1, reason=reason, m...|upload extraction|
|validate L83|quality.py|input correct-aa irukka check pannum|upload extraction flow|units, count|guard u['location'].startswith(('pdf:', 'scan:')) -> require -> list -> range -> len -> u['location'].startswith|units|upload extraction|

### backend/ingestion/sandbox.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|run L16|sandbox.py|upload extraction -> run|upload extraction flow|data, kind, inspect, page|guard proc.memory_info().rss > 1200 * 1024 ** 2 -> require -> slots.acquire -> os.environ.items -> k.upper -> str|answer|upload extraction|
|run.guard L43|sandbox.py|input correct-aa irukka check pannum|upload extraction flow|...|guard proc.memory_info().rss > 1200 * 1024 ** 2 -> psutil.Process -> child.poll -> proc.memory_info -> child.kill -> child.wait|side effect / None|upload extraction|

### backend/ingestion/schema_v1.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L7|schema_v1.py|schema structure define/change pannum|upload extraction flow|metadata|sa.Table -> col -> sa.String -> sa.DateTime -> sa.func.now|(docs, ledger)|upload extraction|

### backend/ingestion/worker.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|recover L17|worker.py|upload extraction -> recover|work|conn|datetime.now -> timedelta -> conn.execute -> update(d).where(d.c.state == 'run? -> update(d).where|side effect / None|upload extraction|
|work L26|worker.py|upload extraction -> work|upload extraction flow|engine, extract|guard not job -> engine.begin -> recover -> conn.execute(select(d).where(d.c.? -> conn.execute -> select(d).where(d.c.state == 'que...|False / True|upload extraction|

### backend/insights/api.py -> motivation genre

Classes / data types -> Settings, Start

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Settings.safe L33|api.py|input correct-aa irukka check pannum|motivation genre flow|cls, v, info|guard v is not None and (INJECTION.search(v) or any((ord(x) &? -> INJECTION.search -> any -> ord|v|motivation genre|
|start L50|api.py|motivation genre -> start|router.post('/insights/start')|data, user|guard data.kind == 'ISBN' -> isbn_pair -> Rejection -> INJECTION.search -> any -> ord|result|motivation genre|
|context L65|api.py|motivation genre -> context|read, generate|db, owner, book, write|guard not b -> select(LibraryBook).where -> select -> db.scalar -> Rejection -> db.execute|(b, sources, n, old, fingerprint)|motivation genre|
|read L108|api.py|related data edukkum|router.get(PATH)|book, user, db|context -> list -> blocked -> config -> bool|{'options': list(POLICIES), 'available': not blocked(config(), True), 'settings': old.settings if ol...|motivation genre|
|generate L121|api.py|motivation genre -> generate|router.post(PATH)|book, data, user, db|guard 'override' not in data.model_fields_set and old -> context -> data.model_dump -> config -> blocked -> build|{'result': old.result, 'cached': True} / {'result': result, 'cached': False}|motivation genre|

### backend/insights/core.py -> motivation genre

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|digest L129|core.py|repeatable fingerprint create pannum|resolve, add|x|sha256(json.dumps(x, sort_keys=Tr? -> sha256 -> json.dumps(x, sort_keys=True, def? -> json.dumps|sha256(json.dumps(x, sort_keys=True, default=str).encode()).hexdigest()|motivation genre|
|norm L133|core.py|consistent format-ku maathum|resolve, add|x|' '.join(unicodedata.normalize('N? -> ' '.join -> unicodedata.normalize('NFKC', x).? -> unicodedata.normalize|' '.join(unicodedata.normalize('NFKC', x).split()).casefold()|motivation genre|
|resolve L137|core.py|motivation genre -> resolve|motivation genre flow|book, docs|guard not clean or clean in seen or INJECTION.search(clean) -> set -> norm -> INJECTION.search -> seen.add -> sources.append|(sources, excluded)|motivation genre|
|resolve.add L143|core.py|validated result save pannum|resolve|kind, ref, trust, value, version|guard not clean or clean in seen or INJECTION.search(clean) -> norm -> INJECTION.search -> seen.add -> sources.append -> len|side effect / None|motivation genre|
|classify L231|core.py|genre signal kandupidikkum|build|sources, details|guard genre and s['id'] not in hits.setdefault(genre, []) -> set -> topics.update -> re.search -> re.escape -> re.findall|{'suggestion': primary, 'secondary': [] if conflict else ordered[1:], 'support': support, 'topics': ...|motivation genre|
|build L291|core.py|motivation genre -> build|motivation genre flow|title, sources, excluded, details, settings|guard re.search('exam/study/learn', goal, re.IGNORECASE) -> classify -> settings.get -> dict -> zip -> re.search|{'title': title, 'mode': 'Local rules' if sources else 'General encouragement', 'state': state, 'gen...|motivation genre|

### backend/insights/provider.py -> motivation genre

Classes / data types -> Choice

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|config L32|provider.py|motivation genre -> config|motivation genre flow|prefix|os.getenv -> value -> re.fullmatch -> int -> dict|os.getenv(prefix + k, '') / dict(key=os.getenv('SARVAM_API_KEY', ''), model=value('MODEL'), enabled=...|motivation genre|
|config.value L33|provider.py|motivation genre -> value|config, number|k|os.getenv|os.getenv(prefix + k, '')|motivation genre|
|config.number L36|provider.py|motivation genre -> number|config|k|value -> re.fullmatch -> int|int(v) if re.fullmatch('[0-9]{1,7}', v) else 0|motivation genre|
|blocked L65|provider.py|consent, config, budget gate check pannum|reserve, assist|p, consent|guard not consent -> p['key'].strip -> min|'Consent required' / 'Budget unavailable'|motivation genre|
|reserve L85|provider.py|call-ku mun cost othukkum|assist|engine, p, owner, book, key, consent, size, operation|guard blocked(p, consent) or not 0 &lt; size &lt;= (1500000 i? -> blocked -> engine.begin -> c.execute -> select -> func.pg_advisory_xact_lock|None / c.scalar(insert(ledger).values(request=uuid4(), owner=owner, book=book, fingerprint=key, term...|motivation genre|
|reserve.total L93|provider.py|motivation genre -> total|reserve|t|select -> func.sum -> func.coalesce -> c.scalar -> q.where|c.scalar(q.where(t.c.state != 'released') if t is ledger else q) or 0|motivation genre|
|transition L128|provider.py|usage state update pannum|assist|engine, request, before, after, receipt|guard (before, after) not in {('reserved', 'released'), ('res? -> engine.begin -> c.execute -> update(ledger).where(ledger.c.req? -> update(ledger).where -> update|side effect / None|motivation genre|
|payload L145|provider.py|motivation genre -> payload|assist|options, p|json.dumps({'model': MODEL, 'max_? -> json.dumps -> Choice.model_json_schema|json.dumps({'model': MODEL, 'max_tokens': p['max_tokens'], 'reasoning_effort': None, 'messages': [{'...|motivation genre|
|parse_response L170|provider.py|motivation genre -> parse response|assist|raw, options|guard len(raw) > 16384 -> len -> json.loads -> Choice.model_validate_json -> options.get -> data.get|(answer, receipt)|motivation genre|
|assist L191|provider.py|motivation genre -> assist|motivation genre flow|engine, p, owner, book, key, consent, result, transport|guard reason -> blocked -> g['references'].items -> payload -> reserve -> len|reason / None|motivation genre|

### backend/insights/schema.py -> motivation genre

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|schema.py|schema structure define/change pannum|motivation genre flow|meta|c -> sa.DateTime -> sa.func.now -> sa.Table -> sa.String|c('updated', sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()) / (snapshot, ...|motivation genre|
|tables.stamp L8|schema.py|repeatable fingerprint create pannum|tables|...|c -> sa.DateTime -> sa.func.now|c('updated', sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now())|motivation genre|

### backend/learning.py -> gaps

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|summary L20|learning.py|records-la irundhu display data calculate pannum|project|records|guard values[-2:] == [False, False] -> len -> set -> sum|{'status': status, 'attempts': len(records), 'scored': len(values), 'correct': sum(values), 'recent'...|gaps|
|project L52|learning.py|records-la irundhu display data calculate pannum|learning|items, past, fiction|guard c -> candidate -> NEEDS.fullmatch -> concepts.setdefault -> w.casefold -> links.append|{'concepts': results, 'relations': links, 'timeline': timeline, 'story': fiction, 'recap': items[:5]...|gaps|
|learning L122|learning.py|gaps -> learning|router.post('/learning')|book, q, user, db|lock -> facts -> project -> history -> story|project(items, history(db, owner, book, q, items), story(db, owner, book))|gaps|

### backend/localdb.py -> DB setup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|names L17|localdb.py|DB setup -> names|local_url, provision|target|guard target not in TARGETS -> ValueError|(name, name + '_owner', name + '_app')|DB setup|
|local_url L24|localdb.py|DB setup -> local url|DB setup flow|target, owner|names -> URL.create -> (ROOT / role).read_text().strip -> (ROOT / role).read_text|URL.create('postgresql+psycopg', username=role, password=(ROOT / role).read_text().strip(), host=HOS...|DB setup|
|provision L37|localdb.py|DB setup -> provision|DB setup flow|...|guard not (ROOT / 'pgdata' / 'PG_VERSION').exists() -> (ROOT / 'pgdata' / 'PG_VERSION').? -> RuntimeError -> psycopg.connect -> (ROOT / 'pg-password').read_text(? ?...|psycopg.connect(host=HOST, port=PORT, dbname=db, user='foundation', password=(ROOT / 'pg-password')....|DB setup|
|provision.connect L41|localdb.py|DB setup -> connect|provision|db|psycopg.connect -> (ROOT / 'pg-password').read_text(? -> (ROOT / 'pg-password').read_text|psycopg.connect(host=HOST, port=PORT, dbname=db, user='foundation', password=(ROOT / 'pg-password')....|DB setup|

### backend/main.py -> app startup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|reject L42|main.py|app startup -> reject|create_app, invalid, http_error|request, status, code, message|Error -> JSONResponse -> body.model_dump|JSONResponse(body.model_dump(mode='json'), status_code=status)|app startup|
|create_app L47|main.py|app startup -> create app|app startup flow|config|guard app.state.engine is not None -> Settings.load -> app.state.engine.dispose -> FastAPI -> Search -> OpenLibrary|reject(request, 422, 'invalid_reading', 'Check the range, duration, date and confirmation.') / app|app startup|
|create_app.lifespan L51|main.py|app startup -> lifespan|app startup flow|app|guard app.state.engine is not None -> app.state.engine.dispose|side effect / None|app startup|
|create_app.invalid L73|main.py|app startup -> invalid|app.exception_handler(RequestValidationError)|request, exc|guard request.url.path.startswith('/api/v1/reading') -> request.url.path.startswith -> reject -> exc.errors -> str|reject(request, 422, 'invalid_reading', 'Check the range, duration, date and confirmation.') / rejec...|app startup|
|create_app.http_error L119|main.py|app startup -> http error|app.exception_handler(HTTPException)|request, exc|reject|reject(request, exc.status_code, 'request_error', 'Request not supported.')|app startup|
|create_app.denied L125|main.py|app startup -> denied|app.exception_handler(Rejection)|request, exc|reject|reject(request, exc.status, exc.code, exc.message)|app startup|
|create_app.guarded L128|main.py|app startup -> guarded|create_app, boundary|request, call_next|guard request.url.path.startswith('/api/') -> request.url.path.startswith -> request.headers.getlist -> reject -> request.headers.get -> bool|reject(request, 403, 'origin', 'Request not allowed.') / await call_next(request)|app startup|
|create_app.boundary L183|main.py|app startup -> boundary|app.middleware('http')|request, call_next|guard request.method == 'POST' and request.url.path.endswith(? -> uuid4 -> request.url.path.endswith -> app.state.uploads.locked -> reject -> asyncio.timeout|reject(request, 429, 'busy', 'Uploads busy. Try again shortly.') / response|app startup|
|create_app.health L220|main.py|app startup -> health|app.get('/health')|...|direct result|dict[str, str]|app startup|

### backend/memory.py -> recall

Classes / data types -> Window, Review

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|replay L35|memory.py|events thirumba apply pannum|project|rows, now|guard not card -> str -> Card -> int -> digest -> scheduler.review_card|{'revision': len(rows), 'last': str(active[-1].id) if active else None, 'reviews': len(active), 'fai...|recall|
|budget L62|memory.py|recall -> budget|memory|plan, now, minutes|guard not plan -> now.astimezone(ZoneInfo(plan.inpu? -> now.astimezone -> ZoneInfo -> plan.result['capacity'].get -> sum|minutes / max(0, min(minutes, (cap - used) // 60))|recall|
|queue L77|memory.py|time budget-kulla review terms select pannum|memory|cards, minutes, now|ready.sort|[x['term'] for x in ready[:minutes // 2]]|recall|
|project L83|memory.py|records-la irundhu display data calculate pannum|memory|db, owner, book, q, concepts, now|db.execute(select(events).where(e? -> db.execute -> select(events).where(events.c.own? -> select(events).where -> select|cards|recall|
|memory L120|memory.py|recall -> memory|router.post('')|book, q, user, db|learning -> datetime.now -> budget -> latest -> project|{'cards': cards, 'minutes': minutes, 'queue': queue(cards, minutes, now), 'model': VERSION}|recall|
|rate L135|memory.py|validated result save pannum|router.post('/rate')|book, q, user, db|guard not prev or (q.rating is None) == (q.undo is None) -> memory -> next -> Rejection -> q.model_dump -> db.execute(select(events).where(e...|result / memory(book, q, user, db)|recall|

### backend/memory_schema.py -> recall

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|memory_schema.py|schema structure define/change pannum|recall flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('review_events', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_ke...|recall|

### backend/models.py -> table mapping

Classes / data types -> Base, LibraryBook, User, LoginSession

### backend/planner/api.py -> reading calendar

Classes / data types -> Preview, Confirm, Version

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|latest L46|api.py|related data edukkum|compute|db, owner|db.execute(select(plans).where(pl? -> db.execute -> select(plans).where(plans.c.owner? -> select(plans).where -> select|db.execute(select(plans).where(plans.c.owner == owner).order_by(plans.c.sequence.desc()).limit(1)).f...|reading calendar|
|history L56|api.py|related data edukkum|router.get('')|user, db|older|list[Version]|reading calendar|
|older L61|api.py|reading calendar -> older|router.get('/older/{before}')|before, user, db|guard before is not None -> select(plans).where -> select -> q.where -> Version.model_validate -> db.execute|list[Version]|reading calendar|
|detail L72|api.py|related data edukkum|router.get('/{version}')|version, user, db|guard not row -> db.execute(select(plans).where(pl? -> db.execute -> select(plans).where -> select -> Rejection|Version|reading calendar|
|conflict L81|api.py|reading calendar -> conflict|check_revision, confirm|message|Rejection|side effect / None|reading calendar|
|check_revision L85|api.py|input correct-aa irukka check pannum|compute|data, old|guard data.start &lt; data.local_today() -> data.local_today -> Rejection -> conflict -> RequestPlan.model_validate -> any|side effect / None|reading calendar|
|extent L109|api.py|reading calendar -> extent|compute|db, owner, b, g, notes|guard g.unit == 'page' -> notes.append -> db.execute(select(d.kind, d.versi? -> db.execute -> select(d.kind, d.version, d.check? -> select|(g.total or b.pages, 'Reader boundary' if g.total else b.origin + ' metadata, verify edition') / (g....|reading calendar|
|compute L156|api.py|reading calendar -> compute|calculate|db, owner, data|guard saved -> latest -> check_revision -> set -> context -> owned.add|(Result(status='insufficient', jobs=jobs, capacity={}, issues=missing), old) / (plan(data, jobs, own...|reading calendar|
|signature L210|api.py|repeatable fingerprint create pannum|preview, confirm|owner, data, result, expires, db|list -> db.scalars -> select(reading_events.c.id).where? -> select(reading_events.c.id).where -> select|hmac.digest(SECRET, content.encode(), 'sha256').hex()|reading calendar|
|calculate L233|api.py|reading calendar -> calculate|preview, confirm|db, owner, data|guard not LIMIT.acquire(False) -> LIMIT.acquire -> Rejection -> compute -> LIMIT.release|compute(db, owner, data)|reading calendar|
|preview L243|api.py|save panna mun result kaattum|router.post('/preview')|data, user, db|guard result.status != 'feasible' -> calculate -> Preview -> int -> time.time -> signature|Preview|reading calendar|
|confirm L257|api.py|verified preview persist pannum|router.post('/confirm', status_code=201)|data, user, db|guard data.expires &lt;= time.time() or result.status != 'fea? -> db.execute -> select -> func.pg_advisory_xact_lock -> calculate -> time.time|Version|reading calendar|
|sources L303|api.py|reading calendar -> sources|router.get('/sources/{book}')|book, user, db|guard saved -> context -> saved.settings.get -> db.execute -> select(d.id, d.kind, d.name, d.re? -> select|dict|reading calendar|

### backend/planner/domain.py -> reading calendar

Classes / data types -> Input, Goal, RequestPlan, Job, Slot

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Goal.dates L53|domain.py|reading calendar -> dates|date_input|cls, v|guard v is not None and type(v) is not date and (not isinstan? -> type -> isinstance -> re.fullmatch -> ValueError|v|reading calendar|
|Goal.valid L66|domain.py|reading calendar -> valid|reading calendar flow|self|guard (self.unit == 'page') != (self.document is None) -> ValueError -> bool|self|reading calendar|
|RequestPlan.date_input L97|domain.py|reading calendar -> date input|reading calendar flow|cls, v|Goal.dates|Goal.dates(v)|reading calendar|
|RequestPlan.valid L101|domain.py|reading calendar -> valid|reading calendar flow|self|guard any((ord(c) &lt; 32 for c in self.reason)) -> any -> ord -> ValueError -> ZoneInfo -> timedelta|self|reading calendar|
|RequestPlan.local_today L135|domain.py|reading calendar -> local today|reading calendar flow|self|datetime.now(ZoneInfo(self.timezo? -> datetime.now -> ZoneInfo|datetime.now(ZoneInfo(self.timezone)).date()|reading calendar|
|Job.cost L161|domain.py|reading calendar -> cost|reading calendar flow|self|direct result|self.read + self.assess + self.revise|reading calendar|
|Job.remaining L165|domain.py|reading calendar -> remaining|reading calendar flow|self|direct result|self.total - self.offset if self.state == 'active' else 0|reading calendar|
|estimate L169|domain.py|workload/speed kanakku|reading calendar flow|goal, start, total, title, genre, basis, source, edition, notes|guard goal.unit == 'epub' -> ValueError -> timedelta -> Job -> list|Job(book=goal.book, title=title, genre=genre, basis=basis, source=source, edition=edition, unit=goal...|reading calendar|
|Slot.seconds L240|domain.py|reading calendar -> seconds|reading calendar flow|self|direct result|self.reading + self.assessment + self.revision|reading calendar|

### backend/planner/engine.py -> reading calendar

Classes / data types -> Result

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|allocate L24|engine.py|time slots find pannum|verified, alternatives, plan|jobs, calendar, peak|guard not left[j.book] or day &lt; j.first -> calendar.items -> min -> slots.append -> Slot -> any|None / None if any(left.values()) else slots|reading calendar|
|small_search L54|engine.py|time slots find pannum|plan|jobs, cap, budget|guard units is None -> list -> range -> sum -> len -> cap.values|None / rows|reading calendar|
|small_search.search L67|engine.py|reading calendar -> search|small_search|i|guard i == len(units) -> len -> range -> placed.append -> search -> placed.pop|True / False|reading calendar|
|proofs L113|engine.py|reading calendar -> proofs|plan|jobs, cap|guard j.remaining > sum((v // j.cost for v in window)) -> cap.items -> sum -> reasons.append -> sorted|reasons|reading calendar|
|verified L134|engine.py|reading calendar -> verified|alternatives|jobs, cap, owned|allocate -> validate|slots is not None and (not validate(jobs, cap, slots, owned))|reading calendar|
|alternatives L139|engine.py|time slots find pannum|plan|jobs, cap, extended, owned|guard verified(jobs, extra(high), owned) -> min -> cap.items -> verified -> extra -> options.append|{d: min(86400, v + 60 * m) if v else 0 for d, v in cap.items()} / options|reading calendar|
|alternatives.extra L142|engine.py|reading calendar -> extra|alternatives|m|min -> cap.items|{d: min(86400, v + 60 * m) if v else 0 for d, v in cap.items()}|reading calendar|
|plan L174|engine.py|reading calendar -> plan|reading calendar flow|req, jobs, owned|guard not reasons and slots is None -> sorted -> str -> max -> timedelta -> range|(seconds + count * 60 - 1) // (count * 60) if count else None / result|reading calendar|
|plan.avg L188|engine.py|reading calendar -> avg|plan|seconds, count|direct result|(seconds + count * 60 - 1) // (count * 60) if count else None|reading calendar|

### backend/planner/schema.py -> reading calendar

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|schema.py|schema structure define/change pannum|reading calendar flow|meta|sa.Table -> c -> sa.ForeignKey -> sa.DateTime -> sa.func.now|(versions, members)|reading calendar|

### backend/planner/validator.py -> reading calendar

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|validate L7|validator.py|input correct-aa irukka check pannum|reading calendar flow|jobs, capacity, slots, owned, request|guard len(by_id) != len(jobs) or set(by_id) != owned -> set -> Counter -> len -> issues.add -> by_id.get|sorted(issues)|reading calendar|

### backend/practice.py -> teach-back

Classes / data types -> Practice, Answer

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|assess L40|practice.py|answer structure check pannum|answer|term, key, recall, response|set -> re.findall -> response.casefold -> bool -> len|{'recall': recall.strip().casefold() == key, 'application': result, 'feedback': 'Check the proposed ...|teach-back|
|follow L79|practice.py|teach-back -> follow|answer|term, response|rank -> int -> scores.argmax|(options[int(scores.argmax())], 'local MiniLM and lexical ranking') / (options[1], 'fixed fallback')|teach-back|
|context L92|practice.py|teach-back -> context|practice, answer|db, user, book, q|guard q.final and (not complete) -> learning -> next -> status -> Rejection -> project|(bank, past, coverage)|teach-back|
|practice L131|practice.py|teach-back -> practice|router.post('/practice')|book, q, user, db|guard not bank -> context -> db.scalar -> select(insights.c.settings).where -> select -> settings.get|dict|teach-back|
|practice.priority L157|practice.py|teach-back -> priority|teach-back flow|ref|sum|(sum((p['ref'] == ref and p['final'] == q.final for p in past)), card['term'] not in gaps, card['est...|teach-back|
|answer L204|practice.py|teach-back -> answer|router.post('/practice/answer')|book, q, user, db|guard q.ref not in bank or not q.response.strip() or '\x00' i? -> context -> q.response.strip -> Rejection -> digest -> q.model_dump|dict|teach-back|

### backend/practice_schema.py -> teach-back

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|practice_schema.py|schema structure define/change pannum|teach-back flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('teachbacks', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_key=T...|teach-back|

### backend/quiz.py -> checkpoint

Classes / data types -> Scope, Checkpoint, Response

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|facts L44|quiz.py|usable evidence edukkum|review|db, owner, book, q|guard library(db, owner, book)[1] != q.edition -> library -> Rejection -> Query -> corpus -> UNSAFE.search|result / result|checkpoint|
|history L68|quiz.py|related data edukkum|review|db, owner, book, q, items|db.execute -> select(attempts).where(attempts.c? -> select(attempts).where -> select -> r.at.isoformat|[r.result / {'at': r.at.isoformat()} for r in rows if r.result['ref'] in valid]|checkpoint|
|count L85|quiz.py|checkpoint -> count|candidate, review|db, owner, book, q, items|guard not items -> e.payload.get -> current -> any -> sum -> str|0 / len({v['unit'] for v in items})|checkpoint|
|difficulty L111|quiz.py|past result vachu level select pannum|review|past|guard not scores ...|'standard' / 'challenge' if scores[-2:] == [True, True] else 'standard'|checkpoint|
|candidate L120|quiz.py|checkpoint -> candidate|validate, review|item, form, genre, level|guard len(terms) &lt; 2 -> list -> dict.fromkeys -> w.casefold -> re.findall -> w.lower|None / {'id': digest([item['stamp'], prompt.casefold(), form]), 'ref': item['ref'], 'unit': item['un...|checkpoint|
|validate L184|quiz.py|input correct-aa irukka check pannum|review|item, c|guard c is None or c != candidate(item, c['form'], c['genre']? -> candidate -> ValueError|side effect / None|checkpoint|
|score L189|quiz.py|match quality evaluate pannum|submit|c, response, method|guard method == 'skip' -> response.strip -> Rejection -> response.strip().casefold|(None, 'Skipped. No inference.') / (correct, ('Correct. ' if correct else 'Compare your answer with ...|checkpoint|
|review L202|quiz.py|checkpoint -> review|preview, submit|db, owner, book, q|guard q.focus -> facts -> history -> count -> difficulty -> db.scalar|(question, {'history': past, 'eligible': progress, 'level': level, 'question': {k: v for k, v in que...|checkpoint|
|preview L263|quiz.py|save panna mun result kaattum|router.post('/quiz')|book, q, user, db|review|review(db, user[0].id, book, q)[1]|checkpoint|
|submit L268|quiz.py|validated result save pannum|router.post('/quiz/answer')|book, q, user, db|guard not q.confirmed -> lock -> review -> Rejection -> score -> db.execute|status / review(db, owner, book, q)[1]|checkpoint|

### backend/quiz_schema.py -> checkpoint

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|quiz_schema.py|schema structure define/change pannum|checkpoint flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('quiz_attempts', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_ke...|checkpoint|

### backend/reading/api.py -> progress

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|library L26|api.py|progress -> library|status, open_file, content|db, owner, book|guard not b -> db.scalar -> select(LibraryBook).where -> select -> Rejection -> digest|(b, digest([owner, b.id, b.title, b.isbn, b.record, b.details.get('edition'), b.pages]))|progress|
|lock L37|api.py|progress -> lock|move, record, revise|db, owner|db.execute -> select -> func.pg_advisory_xact_lock|side effect / None|progress|
|resource L41|api.py|progress -> resource|open_file, content, move|db, owner, book, doc, edition|guard not row -> db.execute(select(d).where(d.c.id? -> db.execute -> select(d).where -> select -> d.c.kind.in_|(row, {'id': doc, 'stamp': digest([edition, doc, row.version, row.checksum]), 'kind': row.kind, 'cou...|progress|
|check_location L104|api.py|input correct-aa irukka check pannum|open_file, content, move|meta, sections, unit, block|guard not 1 &lt;= unit &lt;= meta['count'] or not 0 &lt;= blo? -> len -> Rejection|side effect / None|progress|
|rows L111|api.py|progress -> rows|current, record|db, owner, book|db.execute(select(events).where(e? -> db.execute -> select(events).where(events.c.own? -> select(events).where -> select|db.execute(select(events).where(events.c.owner == owner, events.c.book == book).order_by(events.c.at...|progress|
|current L119|api.py|identity illa access scope check pannum|status, revise|db, owner, book, edition|effective -> rows|effective([x for x in rows(db, owner, book) if x.payload['edition'] == edition])|progress|
|compatible L125|api.py|progress -> compatible|status, revise|active, job|guard job['unit'] != 'page' -> job['source'].split -> UUID -> next -> x.payload.get -> int|aggregate(active, job['total'], document, key)|progress|
|status L144|api.py|progress -> status|summary, record|db, owner, book|guard file.state == 'failed' and file.kind == 'epub' -> library -> current -> aggregate -> db.execute -> select(d.c.id, d.c.kind, d.c.name...|{'edition': edition, 'physical': physical, 'sources': sources, 'target': target, 'claims': [{'id': x...|progress|
|summary L224|api.py|records-la irundhu display data calculate pannum|router.get('')|book, user, db|status|dict|progress|
|open_file L229|api.py|progress -> open file|router.get('/files/{doc}')|book, doc, user, db|guard saved and saved.stamp == meta['stamp'] -> library -> resource -> db.execute(select(pos).where(pos.? -> db.execute -> select(pos).where|dict|progress|
|content L252|api.py|progress -> content|router.get('/files/{doc}/{unit}')|book, doc, unit, request, user, db|guard 'range' in request.headers -> library -> resource -> Rejection -> check_location -> dict|dict|progress|
|move L273|api.py|progress -> move|router.post('/files/{doc}/position')|book, doc, data, user, db|guard data.stamp != meta['stamp'] or data.revision != (existi? -> lock -> library -> resource -> check_location -> db.execute(select(pos).where(pos....|dict|progress|
|record L304|api.py|validated result save pannum|router.post('/events')|book, data, user, db|guard prior -> lock -> library -> data.model_dump -> rows -> next|dict|progress|
|revise L388|api.py|progress -> revise|router.post('/revision')|book, user, db|guard not old -> lock -> library -> latest -> Rejection -> RequestPlan.model_validate|dict|progress|

### backend/reading/domain.py -> progress

Classes / data types -> Input, Move, Claim, Undo

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Claim.check L40|domain.py|input correct-aa irukka check pannum|progress flow|self|guard not self.confirmed or self.last &lt; self.first or self? -> datetime.now(UTC).date -> timedelta -> datetime.now|self|progress|
|validate_claim L68|domain.py|input correct-aa irukka check pannum|progress flow|data, edition, total, resource, existing|guard data.edition != edition -> Rejection -> p.get -> max -> min|'physical' / resource['kind']|progress|
|coverage L108|domain.py|overlap merge panni unique units kanakku|aggregate|ranges, total|guard merged and start &lt;= merged[-1][1] + 1 -> sorted -> max -> merged.append -> sum -> unread.append|{'ranges': merged, 'unique': count, 'continuous': merged[0][1] if merged and merged[0][0] == 1 else ...|progress|
|effective L135|domain.py|withdrawn claims exclude pannum|progress flow|rows|direct result|[r for r in rows if not r.undo and r.id not in removed]|progress|
|aggregate L140|domain.py|overlap merge panni unique units kanakku|progress flow|rows, total, doc, stamp|guard doc is not None -> ranges.append -> r.payload.get -> min -> coverage|coverage(ranges, total)|progress|
|pace L156|domain.py|workload/speed kanakku|progress flow|row|guard seconds &lt; 60 or not seconds &lt;= 3600 * n &lt;= 240? -> p.get|None / {'units': n, 'seconds': seconds, 'per_hour': 3600 * n // seconds, 'source': 'visible interact...|progress|

### backend/reading/schema.py -> progress

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|schema.py|schema structure define/change pannum|progress flow|meta|c -> sa.String -> sa.DateTime -> sa.func.now -> sa.ForeignKeyConstraint|[c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullable=False), c('stamp', sa.String(64), ...|progress|
|tables.shared L8|schema.py|progress -> shared|tables|...|c -> sa.String -> sa.DateTime -> sa.func.now -> sa.ForeignKeyConstraint|[c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullable=False), c('stamp', sa.String(64), ...|progress|

### backend/recovery.py -> return recap

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|journey L20|recovery.py|return recap -> journey|recovery|db, owner, book|db.scalar -> select(plans.c.inputs).join(plan_? -> select(plans.c.inputs).join -> select -> plans.c.sequence.desc|next((g['state'] for g in (data or {}).get('books', []) if g['book'] == str(book)), 'active')|return recap|
|eligibility L38|recovery.py|recap offer varanuma decide pannum|recovery|info, state, today|guard any((c['remaining'] == 0 for c in [info['physical'], *[? -> any -> datetime.fromisoformat(str(r['day? -> datetime.fromisoformat -> str -> max|{'state': state, 'days': gap, 'offer': bool(state == 'active' and gap and (gap >= 7))}|return recap|
|recovery L54|recovery.py|return recap -> recovery|router.get('/recovery')|book, user, db|guard not r['offer'] -> lock -> status -> datetime.now -> eligibility -> journey|dict|return recap|

### backend/repository.py -> account lookup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|by_email L6|repository.py|account lookup -> by email|account lookup flow|db, email|db.scalar -> select(User).where -> select|db.scalar(select(User).where(User.email == email))|account lookup|
|principal L10|repository.py|identity illa access scope check pannum|account lookup flow|db, key|db.execute(select(User, LoginSess? -> db.execute -> select(User, LoginSession).join(L? -> select(User, LoginSession).join -> select|db.execute(select(User, LoginSession).join(LoginSession, User.id == LoginSession.user_id).where(Logi...|account lookup|
|revoke L23|repository.py|session close pannum|account lookup flow|db, user_id, key|db.execute -> update(LoginSession).where(LoginS? -> update(LoginSession).where -> update -> LoginSession.revoked_at.is_|side effect / None|account lookup|

### backend/retrieval.py -> source search

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|model L26|retrieval.py|source search -> model|embed, pieces|...|guard sha256((ROOT / name).read_bytes()).hexdigest() != expec? -> HASHES.items -> sha256((ROOT / name).read_bytes()? -> sha256 -> (ROOT / name).read_bytes -> ValueEr...|(t, ort.InferenceSession(str(ROOT / 'model_quint8_avx2.onnx'), opt, providers=['CPUExecutionProvider...|source search|
|embed L40|retrieval.py|text-a vector-aa maathum|rank|texts|model -> range -> len -> t.encode_batch -> np.array|np.vstack(result)|source search|
|pieces L63|retrieval.py|usable evidence edukkum|source search flow|text, width, overlap|guard text[a:b].strip() -> model()[0].encode -> model -> range -> len -> min|side effect / None|source search|
|words L75|retrieval.py|source search -> words|bm25|text|re.findall -> text.casefold|[x for x in re.findall('[\\w\\u0b80-\\u0bff]+', text.casefold()) if x not in ['the', 'for', 'and', '...|source search|
|bm25 L112|retrieval.py|match quality evaluate pannum|rank|query, texts|Counter -> words -> sum -> len -> c.values|scores|source search|
|rank L129|retrieval.py|match quality evaluate pannum|source search flow|question, texts|guard metric[k] > 0 -> embed -> bm25 -> np.zeros -> len -> enumerate|(lex, dense, combined)|source search|

### backend/routes.py -> auth HTTP

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|settings L19|routes.py|auth HTTP -> settings|current, ready, login|request|direct result|request.app.state.settings|auth HTTP|
|current L23|routes.py|identity illa access scope check pannum|auth HTTP flow|request, db|identity.authenticate -> request.cookies.get -> settings|identity.authenticate(db, request.cookies.get(settings(request).cookie, ''))|auth HTTP|
|throttled L30|routes.py|request limit check pannum|register, login|request, data|security.limit|security|auth HTTP|
|ready L37|routes.py|auth HTTP -> ready|router.get('/health/ready')|db, request, response|guard settings(request).environment == 'test' -> db.execute -> select(table.id).limit -> select -> settings -> Status|Status|auth HTTP|
|register L46|routes.py|account create pannum|router.post('/auth/register', status_code=202)|data, request, db|identity.register -> throttled -> Status|Status|auth HTTP|
|login L52|routes.py|identity illa access scope check pannum|router.post('/auth/login')|data, request, response, db|settings -> identity.login -> throttled -> request.cookies.get -> response.set_cookie|Account|auth HTTP|
|me L74|routes.py|auth HTTP -> me|router.get('/auth/me')|principal|Account.model_validate|Account|auth HTTP|
|logout L79|routes.py|session close pannum|router.post('/auth/logout')|request, response, db, principal, payload|identity.logout -> settings -> response.delete_cookie -> Status|Status|auth HTTP|

### backend/security.py -> password safety

Classes / data types -> Security

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|digest L12|security.py|repeatable fingerprint create pannum|limit|token|sha256(token.encode()).digest -> sha256 -> token.encode|sha256(token.encode()).digest()|password safety|
|Security.__init__ L17|security.py|password safety -> init|password safety flow|self|PasswordHasher -> self.hasher.hash -> token_urlsafe -> Lock|side effect / None|password safety|
|Security.verify L25|security.py|input correct-aa irukka check pannum|password safety flow|self, encoded, password|self.hasher.verify|self.hasher.verify(encoded or self.dummy, password) / False|password safety|
|Security.limit L31|security.py|request limit check pannum|password safety flow|self, ip, email|guard n >= limit or len(self.attempts) >= 4096 -> monotonic -> self.attempts.items -> digest -> self.attempts.get -> len|side effect / None|password safety|

### backend/speech.py -> audio

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|validate L10|speech.py|input correct-aa irukka check pannum|transcribe, speak|raw, limit|guard len(raw) > 1500000 -> len -> ValueError -> wave.open -> io.BytesIO -> f.getnframes|(out.getvalue(), n / f.getframerate())|audio|
|call L32|speech.py|audio -> call|transcribe, speak|key, operation, transport|guard len(data) > 2500000 -> channel -> client.stream -> response.raise_for_status -> bytearray -> response.iter_bytes|json.loads(data)|audio|
|transcribe L53|speech.py|audio -> transcribe|audio flow|key, raw, lang, transport|guard lang not in ('en-IN', 'ta-IN', 'mixed') -> call -> validate -> isinstance -> text.strip -> len|text.strip()|audio|
|speak L80|speech.py|audio -> speak|audio flow|key, text, lang, voice, transport|guard lang not in ('ta-IN', 'en-IN') or not 1 &lt;= len(text)? -> len -> call -> validate -> base64.b64decode|validate(base64.b64decode(audio, validate=True), 30)[0]|audio|

### backend/study.py -> notebook timer

Classes / data types -> Action, Note

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|reject L23|study.py|notebook timer -> reject|session, anchor, save|message|Rejection|side effect / None|notebook timer|
|scoped L27|study.py|notebook timer -> scoped|live, session, save|table, owner, book|select(table).where -> select|select(table).where(table.c.owner == owner, table.c.book == book)|notebook timer|
|instant L31|study.py|notebook timer -> instant|live, session, save|db|db.scalar -> select -> func.clock_timestamp|db.scalar(select(func.clock_timestamp()))|notebook timer|
|intervals L35|study.py|notebook timer -> intervals|notebook|timeline, now|guard state in totals -> enumerate -> len -> max -> int -> totals.items|{k: int(v) for k, v in totals.items()}|notebook timer|
|history L44|study.py|related data edukkum|live, session, notebook|row, now|guard row.state == 'active' and now >= row.updated.timestamp(? -> list -> row.updated.timestamp -> line.append|line|notebook timer|
|live L51|study.py|notebook timer -> live|save|db, owner, book, mode|guard r and (not mode or mode == r.mode) and (history(r, inst? -> db.execute(scoped(s, owner, book)? -> db.execute -> scoped(s, owner, book).where -> scoped -> histo...|r.id / None|notebook timer|
|session L70|study.py|notebook timer -> session|router.post('/session')|book, data, user, db|guard data.action == 'start' -> lock -> library -> instant -> at.timestamp -> db.execute(scoped(s, owner, book)...|{'id': r.id} / {'id': data.id}|notebook timer|
|anchor L171|study.py|notebook timer -> anchor|save|db, owner, b, data, edition|guard data.edition != edition -> data.model_dump -> reject -> resource -> check_location -> a.update|a|notebook timer|
|concepts L245|study.py|notebook timer -> concepts|similar|body|aliases.get -> re.findall -> body.casefold|{aliases.get(w, w) for w in re.findall('\\w+', body.casefold()) if w not in {'a', 'the', 'in', 'and'...|notebook timer|
|similar L269|study.py|match quality evaluate pannum|save|a, b|concepts -> bool -> len|bool(x) and (x == y or (len(x & y) >= 3 and len(x & y) / len(x / y) >= 0.65))|notebook timer|
|save L275|study.py|validated result save pannum|router.post('/notes')|book, data, user, db|guard '\x00' in str(data) or any(('\x00' in v for v in (data.? -> lock -> library -> any -> str -> reject|{'id': key, 'similar': [v.id for v in notes if v.id != key and similar(v.body, data.body)]}|notebook timer|
|remove L325|study.py|saved entry remove pannum|router.post('/notes/{key}/delete/{revision}')|book, key, revision, user, db|guard not db.execute(delete(n).where(n.c.owner == owner, n.c.? -> lock -> library -> db.execute -> delete(n).where -> delete|{'deleted': True}|notebook timer|
|notebook L357|study.py|notebook timer -> notebook|router.get('')|book, user, db|guard ok and a['document'] -> library -> db.execute -> scoped(n, owner, book).order_by -> n.c.created.desc -> scoped|{'notes': notes, 'sessions': sessions}|notebook timer|

### backend/study_schema.py -> notebook timer

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|study_schema.py|schema structure define/change pannum|notebook timer flow|meta|c -> sa.CheckConstraint -> sa.ForeignKeyConstraint -> sa.DateTime -> sa.func.clock_timestamp|[c('id', sa.Uuid, primary_key=True), c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullabl...|notebook timer|
|tables.shared L8|study_schema.py|notebook timer -> shared|tables|...|c -> sa.CheckConstraint -> sa.ForeignKeyConstraint -> sa.DateTime -> sa.func.clock_timestamp|[c('id', sa.Uuid, primary_key=True), c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullabl...|notebook timer|

### backend/transport.py -> provider network

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|snapshot L13|transport.py|provider network -> snapshot|provider network flow|...|v.copy -> health.items|{k: v.copy() for k, v in health.items()}|provider network|
|channel L19|transport.py|provider network -> channel|provider network flow|service|guard options.get('trust_env', True) or options.get('follow_r? -> options.get -> ValueError -> isinstance -> httpx.Timeout -> all|side effect / None|provider network|
|channel.receive L29|transport.py|provider network -> receive|provider network flow|response|direct result|side effect / None|provider network|

### backend/tutor.py -> book answer

Classes / data types -> Query, Pick

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|story L43|tutor.py|book answer -> story|corpus|db, owner, book|guard not r -> db.execute(select(insights).where? -> db.execute -> select(insights).where -> select -> r.settings.get|False / genre in ('Fiction', 'Fantasy', 'Science fiction')|book answer|
|corpus L55|tutor.py|usable evidence edukkum|ask|db, owner, book, q|guard q.entry -> story -> str -> db.execute(select(notes).where(no? -> db.execute -> select(notes).where|side effect / None|book answer|
|build L157|tutor.py|book answer -> build|ask|stream|guard UNSAFE.search(text) or not text.strip() -> UNSAFE.search -> text.strip -> pieces -> len -> meta.get|result / result|book answer|
|supports L199|tutor.py|book answer -> supports|retrieve, ask|question, line|all -> re.search|all((not re.search(k, question, re.IGNORECASE) or re.search(v, line, re.IGNORECASE) for k, v in ATTR...|book answer|
|retrieve L206|tutor.py|book answer -> retrieve|ask|q, items|guard not items or UNSAFE.search(q.question) or re.search('sp? -> UNSAFE.search -> re.search -> rank -> q.question.strip().casefold -> q.question.strip|[] / hits[:3]|book answer|
|sentences L249|tutor.py|usable evidence edukkum|retrieve, check, ask|text|v.strip -> re.split|[v.strip() for v in re.split('(?&lt;=[.?!])\\s+/\\n+', text) if v.strip()]|book answer|
|check L253|tutor.py|input correct-aa irukka check pannum|external_pick|pick, hits|guard pick.uncertain -> sentences -> UNSAFE.search -> ValueError|None / (hit, pick.sentence)|book answer|
|external_pick L266|tutor.py|book answer -> external pick|ask|engine, owner, book, q, hits, config, transport|guard not q.external or provider.blocked(config, q.consent) o? -> provider.blocked -> any -> h.get -> json.dumps -> Pick.model_json_schema|None / result or False|book answer|
|explain L368|tutor.py|book answer -> explain|ask|text, q|guard q.level == 'direct' -> re.fullmatch -> text.rstrip -> match.groups -> verb.casefold -> relation.startswith|'ஆதாரத்தில் உள்ள வரி' if tamil else 'From the cited passage' / hint|book answer|
|ask L437|tutor.py|book answer -> ask|router.post('/ask')|book, q, user, db|guard edition != q.edition -> lock -> library -> Rejection -> q.question.strip -> retrieve|gap / {'mode': 'Sarvam selection' if candidate else 'Local extractive', 'answer': explain(line, q), ...|book answer|

### backend/voice.py -> spoken help

Classes / data types -> Voice, Clip, Translation, Speak

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|authorize L45|voice.py|identity illa access scope check pannum|listen, translate, playback|db, user, book, data|guard library(db, owner, book)[1] != data.edition or not data? -> library -> Rejection|owner|spoken help|
|send L52|voice.py|spoken help -> send|listen, translate, playback|request, db, owner, book, operation, data, value, fn|guard stub is not None -> getattr -> fn -> provider.config -> provider.blocked -> Rejection|fn('fixture', stub) / result|spoken help|
|listen L91|voice.py|spoken help -> listen|router.post('/listen')|book, data, request, user, db|authorize -> validate -> base64.b64decode -> Rejection -> send|{'transcript': result, 'confirmed': False}|spoken help|
|translate L111|voice.py|spoken help -> translate|router.post('/translate')|book, data, request, user, db|guard data.lang == 'mixed' or re.search('[{}=&lt;>\\\\']/\\d'? -> authorize -> re.search -> Rejection -> call -> isinstance|result / {'proposal': send(request, db, owner, book, 'translate', data, data.text, convert)}|spoken help|
|translate.convert L118|voice.py|spoken help -> convert|spoken help flow|key, t|guard not isinstance(result, str) or not result.strip() or le? -> call -> isinstance -> result.strip -> len -> result.isprintable|result|spoken help|
|playback L147|voice.py|spoken help -> playback|router.post('/speak')|book, data, request, user, db|guard data.query.external or data.query.edition != data.editi? -> authorize -> Rejection -> ask -> len -> send|{'wav': base64.b64encode(raw).decode(), 'source': data.citation}|spoken help|
