#!/usr/bin/env python3
"""Inline the embedded fonts into src/index.html and write the single-file site."""
import base64, pathlib, sys
root = pathlib.Path(__file__).parent
fonts = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "fonts"
html = (root / "src" / "index.html").read_text()
for key, name in {"ANTON": "anton-latin-400-normal.woff2", "SG400": "space-grotesk-latin-400-normal.woff2",
                  "SG500": "space-grotesk-latin-500-normal.woff2", "SG700": "space-grotesk-latin-700-normal.woff2"}.items():
    html = html.replace(f"__FONT_{key}__", base64.b64encode((fonts / name).read_bytes()).decode())
out = root / "fizzwick.html"
out.write_text(html)
print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
