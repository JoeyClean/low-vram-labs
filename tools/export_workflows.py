"""Export sanitized API and minimally positioned ComfyUI UI workflows.

The input is an API graph. Outputs contain no Bridge paths, credentials,
receipts, or personal filesystem locations.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path


def sanitize(api: dict, h3_steps: int, steppe_steps: int) -> dict:
    graph = copy.deepcopy(api["document"])
    graph["8"]["inputs"]["image"] = "reference_image.png"
    graph["92"]["inputs"]["filename_prefix"] = "low_vram_labs/h3_tiny_steppe"
    graph["144"]["inputs"]["value"] = h3_steps
    graph["202"]["inputs"]["steps"] = steppe_steps
    graph["146"]["inputs"]["value"] = False
    graph["201"]["inputs"]["compile"] = False
    graph["201"]["inputs"]["h3_tiling"] = "auto"
    graph["202"]["inputs"]["spatial"] = True
    graph["202"]["inputs"]["temporal"] = False
    return {
        "version": 1,
        "document": graph,
        "metadata": {
            "workflow": "Low-VRAM Labs H3 Tiny + Steppe",
            "h3_steps": h3_steps,
            "steppe_steps": steppe_steps,
            "source_revision": "r20261213T165546-b667af67bd",
            "configuration_label": "recommended_4x1" if h3_steps == 4 else "experimental_2x1",
            "steppe_temporal": False,
            "benchmark_equivalence": "historical_4x1_or_2x1_receipts_only",
            "private_paths_removed": True,
        },
    }


def ui_graph(api_graph: dict) -> dict:
    nodes = []
    links = []
    link_id = 1
    source_links: dict[tuple[int, int], list[int]] = {}
    for node_id, spec in api_graph["document"].items():
        nid = int(node_id)
        inputs = []
        widgets = []
        for name, value in spec.get("inputs", {}).items():
            if isinstance(value, list) and len(value) == 2 and str(value[0]) in api_graph["document"]:
                source = (int(value[0]), int(value[1]))
                links.append([link_id, source[0], source[1], nid, len(inputs), "*", "*"])
                inputs.append({"name": name, "type": "*", "link": link_id})
                source_links.setdefault(source, []).append(link_id)
                link_id += 1
            else:
                inputs.append({"name": name, "type": "*", "link": None})
                widgets.append(value)
        nodes.append({
            "id": nid,
            "type": spec["class_type"],
            "pos": [80 + (nid % 8) * 260, 80 + (nid // 8) * 180],
            "size": [220, 120],
            "flags": {},
            "order": nid,
            "mode": 0,
            "inputs": inputs,
            "outputs": [{"name": "output", "type": "*", "links": source_links.get((nid, 0), [])}],
            "properties": {},
            "widgets_values": widgets,
        })
    return {
        "last_node_id": max(int(k) for k in api_graph["document"]),
        "last_link_id": link_id - 1,
        "nodes": nodes,
        "links": links,
        "groups": [],
        "config": {},
        "extra": {"ds": {"scale": 1, "offset": [0, 0]}},
        "version": 0.4,
    }


def main() -> None:
    source = Path(sys.argv[1])
    out = Path(sys.argv[2])
    raw = json.loads(source.read_text(encoding="utf-8"))
    for directory, name, h3, steppe in (("experimental", "fast-2x1", 2, 1), ("", "quality-4x1", 4, 1)):
        clean = sanitize(raw, h3, steppe)
        api_dir = out / directory / "api"
        ui_dir = out / directory / "ui"
        api_dir.mkdir(parents=True, exist_ok=True)
        ui_dir.mkdir(parents=True, exist_ok=True)
        (api_dir / f"h3-tiny-steppe-{name}.json").write_text(
            json.dumps(clean, indent=2) + "\n", encoding="utf-8"
        )
        (ui_dir / f"h3-tiny-steppe-{name}.json").write_text(
            json.dumps(ui_graph(clean), indent=2) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()

