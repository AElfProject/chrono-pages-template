"""Load the configured site stylesheet on published mdBook pages (site.post_build)."""

import json
import os
from pathlib import Path
import re
import tomllib
from urllib.parse import quote


# mdBook 0.5 emits this head section for chapters, print, 404 and the no-JS TOC.
MDBOOK_STYLES = b"<!-- Custom theme stylesheets -->"
READER_LINK = re.compile(rb'<link id="chrono-reader-theme" [^>]*>\n')


def apply_theme(out: Path, stylesheet: str) -> None:
    manifest = json.loads((out / "manifest.json").read_bytes())
    for book in manifest["books"]:
        for edition in book["editions"]:
            if not edition["html"]:
                continue
            for page in (out / edition["html"]).rglob("*.html"):
                original = page.read_bytes()
                head, end, body = original.partition(b"</head>")
                if not end or MDBOOK_STYLES not in head:
                    continue
                # A media-only rebuild can revisit pages with the previous setting.
                head = READER_LINK.sub(b"", head)
                if stylesheet:
                    href = quote(os.path.relpath(out / stylesheet, page.parent))
                    head += f'<link id="chrono-reader-theme" rel="stylesheet" media="screen" href="{href}">\n'.encode()
                updated = head + end + body
                if updated != original:
                    page.write_bytes(updated)


if __name__ == "__main__":
    with Path("site.toml").open("rb") as config:
        stylesheet = tomllib.load(config)["site"].get("stylesheet", "")
    apply_theme(Path(os.environ["TBOOK_SITE_OUT"]), stylesheet)
