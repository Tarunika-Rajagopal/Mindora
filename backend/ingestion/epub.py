from io import BytesIO
from pathlib import PurePosixPath
from urllib.parse import unquote
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from defusedxml import ElementTree as xml

from backend.ingestion.quality import clean, observation, require, unit


def safe(path):
    require(
        path
        and len(path) <= 300
        and not path.startswith("/")
        and not any(c in path for c in "\\:\0")
        and not set(path.rstrip("/").split("/")) & {"", ".", ".."},
        "Unsafe EPUB path.",
    )
    return path


def tag(node):
    return node.tag.split("}")[-1].lower()


def parse(data):
    with ZipFile(BytesIO(data)) as archive:
        infos = archive.infolist()
        require(
            0 < len(infos) <= 256
            and infos[0].filename == "mimetype"
            and infos[0].compress_type == ZIP_STORED
        )
        require(
            sum(x.file_size for x in infos) <= 16000000,
            "EPUB expansion limit exceeded.",
        )
        names = set()
        for info in infos:
            name = safe(unquote(info.filename)).casefold()
            require(
                name not in names
                and not info.flag_bits & 1
                and info.compress_type in (ZIP_STORED, ZIP_DEFLATED)
                and (info.external_attr >> 16) & 0o170000 != 0o120000
                and info.file_size <= min(5000000, max(4096, 100 * info.compress_size)),
                "Unsafe, encrypted or excessive EPUB archive.",
            )
            names.add(name)
        require(
            "meta-inf/encryption.xml" not in names and archive.testzip() is None,
            "Encrypted or damaged EPUB.",
        )
        require(archive.read("mimetype") == b"application/epub+zip")

        def tree(path):
            raw = archive.read(safe(path))
            require(len(raw) <= 1000000)
            root = xml.fromstring(raw, forbid_dtd=True)
            require(sum(1 for _ in root.iter()) <= 15000)
            return root

        container = tree("META-INF/container.xml")
        package = safe(container.find(".//{*}rootfile").attrib["full-path"])
        opf = tree(package)
        title = clean(opf.findtext(".//{*}title") or "")[:240]
        metadata = {
            field: [
                clean(item.text)[:240]
                for item in opf.findall("./{*}metadata/{*}" + field)[:12]
                if item.text
            ]
            for field in ("creator", "language", "identifier", "publisher", "date")
        }
        manifest = {}
        for item in opf.findall("./{*}manifest/{*}item"):
            href = safe(unquote(item.attrib["href"]))
            key = item.attrib["id"]
            require(key not in manifest and len(key) <= 120)
            manifest[key] = {
                "path": str(PurePosixPath(package).parent / href),
                "media": item.attrib["media-type"][:100],
            }
        spine = opf.findall("./{*}spine/{*}itemref")
        require(1 <= len(spine) <= 32, "EPUB requires 1 to 32 spine items.")
        units = []
        for i, ref in enumerate(spine):
            key = ref.attrib["idref"]
            path = manifest[key]["path"]
            require(manifest[key]["media"] == "application/xhtml+xml")
            root = tree(path)
            body = root.find(".//{*}body")
            require(body is not None)
            blocks = []
            flags = set()
            links = []

            def visit(node, depth=0, blocks=blocks, flags=flags, links=links):
                require(depth < 60)
                kind = tag(node)
                if kind in (
                    "script",
                    "style",
                    "iframe",
                    "object",
                    "embed",
                    "svg",
                    "form",
                    "audio",
                    "video",
                ):
                    flags.add("active or unsupported element omitted")
                    return
                if kind in ("table", "math", "img"):
                    flags.add("visual structure requires review")
                if kind in ("a", "img"):
                    target = node.get("href") or node.get("src", "")
                    if target and ":" not in target and not target.startswith("/"):
                        links.append(target[:240])
                if (
                    kind
                    in (
                        "p",
                        "pre",
                        "li",
                        "tr",
                        "td",
                        "th",
                        "br",
                        "div",
                        "section",
                        "h1",
                        "h2",
                        "h3",
                        "h4",
                        "h5",
                        "h6",
                    )
                    or not blocks
                ):
                    blocks.append(
                        {"type": kind, "anchor": node.get("id", "")[:120], "text": ""}
                    )
                if node.text:
                    blocks[-1]["text"] += node.text
                for child in node:
                    visit(child, depth + 1)
                    if child.tail:
                        blocks[-1]["text"] += child.tail

            visit(body)
            obs = observation(
                "epub",
                "defusedxml 0.7.1",
                [b for b in blocks if b["text"].strip()],
                references=links[:100],
            )
            units.append(unit(i, path, [obs], "EPUB spine", sorted(flags), chapter=key))
        return {"title": title, "manifest": manifest, **metadata}, units
