"""Reconstruct and verify the private filtered Acc8 LoRA, CPU-only.

This tool does not download or redistribute either artifact. It removes the
100 known incompatible AdaLN tensors (50 A/B pairs) from a locally authorized
original file, then optionally writes a derived safetensors file and compares
its tensor inventory and payload hashes with an existing filtered artifact.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


REMOVED_NAMES = {
    f"diffusion_model.blocks.{block}.adaln_proj.linear.lora_{side}.weight"
    for block in range(50)
    for side in ("A", "B")
}


def payload_hash(value) -> str:
    raw = value.detach().cpu().contiguous().view(__import__("torch").uint8).numpy().tobytes()
    return hashlib.sha256(raw).hexdigest()


def inventory(path: Path) -> dict[str, str]:
    from safetensors import safe_open

    with safe_open(str(path), framework="pt", device="cpu") as handle:
        return {name: payload_hash(handle.get_tensor(name)) for name in sorted(handle.keys())}


def is_removed(name: str) -> bool:
    return name in REMOVED_NAMES


def reconstruct(source: Path, output: Path) -> None:
    from safetensors import safe_open
    from safetensors.torch import save_file

    with safe_open(str(source), framework="pt", device="cpu") as handle:
        tensors = {
            name: handle.get_tensor(name)
            for name in sorted(handle.keys())
            if not is_removed(name)
        }
        metadata = dict(handle.metadata() or {})
    output.parent.mkdir(parents=True, exist_ok=True)
    save_file(tensors, str(output), metadata=metadata)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--expected", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    source = inventory(args.source)
    expected = inventory(args.expected)
    removed = sorted(set(source) - set(expected))
    retained = sorted(set(source) & set(expected))
    mismatched = [name for name in retained if source[name] != expected[name]]
    report = {
        "source_tensor_count": len(source),
        "expected_filtered_tensor_count": len(expected),
        "removed_tensor_count": len(removed),
        "retained_tensor_count": len(retained),
        "removed_match_expected_rule": all(is_removed(name) for name in removed),
        "retained_payload_hashes_match": not mismatched,
        "mismatched_tensors": mismatched,
    }
    if args.output:
        reconstruct(args.source, args.output)
        report["reconstructed_output"] = str(args.output)
        report["reconstructed_inventory"] = inventory(args.output)
        report["reconstructed_matches_expected"] = report["reconstructed_inventory"] == expected
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["removed_tensor_count"] == 100 and report["retained_tensor_count"] == 428 and not mismatched else 1


if __name__ == "__main__":
    raise SystemExit(main())
