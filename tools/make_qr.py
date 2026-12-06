#!/usr/bin/env python
"""Generate a print-ready QR code (PNG + SVG) for the museum URL.

Usage:
    python tools/make_qr.py <url> [output-dir]

The PNG is 1600 x 1600 px with a 5-module quiet zone; the SVG is true vector.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import qrcode
from qrcode.image.svg import SvgPathImage

SVG_NS = "http://www.w3.org/2000/svg"

TARGET_PX = 1600
BORDER = 5          # modules of white space on every side
INK = "#26332c"


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("usage: python tools/make_qr.py <url> [output-dir]")
    url = sys.argv[1]
    out_dir = Path(sys.argv[2] if len(sys.argv) > 2 else "二维码")
    out_dir.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_Q,
        box_size=1,
        border=BORDER,
    )
    qr.add_data(url)
    qr.make(fit=True)

    modules = qr.modules_count + BORDER * 2
    qr.box_size = max(1, round(TARGET_PX / modules))
    img = qr.make_image(fill_color=INK, back_color="white").convert("RGB")
    if img.size[0] != TARGET_PX:
        img = img.resize((TARGET_PX, TARGET_PX), resample=0)  # nearest neighbour

    png_path = out_dir / "words-without-borders-qr-1600.png"
    img.save(png_path, optimize=True)

    svg = qr.make_image(image_factory=SvgPathImage)
    svg_path = out_dir / "words-without-borders-qr.svg"
    svg.save(svg_path)

    # Make the SVG print-safe: white background, a fixed physical size,
    # crisp module edges, and no non-standard qrcode attributes.
    ET.register_namespace("", SVG_NS)
    tree = ET.parse(svg_path)
    root = tree.getroot()
    root.attrib.pop("fill_color", None)
    root.attrib.pop("back_color", None)
    root.set("width", "160mm")
    root.set("height", "160mm")
    root.set("shape-rendering", "crispEdges")
    viewbox = root.get("viewBox", "0 0 100 100").split()
    rect = ET.Element(
        f"{{{SVG_NS}}}rect",
        {
            "x": viewbox[0],
            "y": viewbox[1],
            "width": viewbox[2],
            "height": viewbox[3],
            "fill": "#ffffff",
        },
    )
    root.insert(0, rect)
    for path in root.iter(f"{{{SVG_NS}}}path"):
        path.set("fill", "#000000")
    tree.write(svg_path, encoding="utf-8", xml_declaration=True)

    print(f"URL   {url}")
    print(f"PNG   {png_path} ({img.size[0]}x{img.size[1]} px, {BORDER}-module quiet zone)")
    print(f"SVG   {svg_path} (vector)")


if __name__ == "__main__":
    main()
