import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def apply_italic_styles(excalidraw_path: Path, svg_path: Path) -> None:
    scene = json.loads(excalidraw_path.read_text(encoding="utf-8"))
    italic_groups: list[tuple[str, list[str]]] = []
    for element in scene.get("elements", []):
        if element.get("type") != "text":
            continue
        custom = element.get("customData") or {}
        if not custom.get("italic"):
            continue
        color = element.get("strokeColor", "#000000")
        lines = element.get("text", "").split("\n")
        italic_groups.append((color, lines))

    if not italic_groups:
        return

    tree = ET.parse(svg_path)
    root = tree.getroot()
    text_tag = f"{{{SVG_NS}}}text"

    for group in root.iter(f"{{{SVG_NS}}}g"):
        text_nodes = [child for child in group if child.tag == text_tag]
        if not text_nodes:
            continue
        node_lines = [node.text or "" for node in text_nodes]
        node_color = text_nodes[0].attrib.get("fill", "")
        for color, lines in italic_groups:
            if node_lines == lines and node_color.lower() == color.lower():
                for node in text_nodes:
                    node.set("font-style", "italic")
                break

    tree.write(svg_path, encoding="utf-8", xml_declaration=False)


def main() -> int:
    if len(sys.argv) != 3:
        sys.stderr.write("Usage: apply_excalidraw_styles.py <scene.excalidraw> <output.svg>\n")
        return 1
    apply_italic_styles(Path(sys.argv[1]), Path(sys.argv[2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
