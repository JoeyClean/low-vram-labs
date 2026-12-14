"""CPU-only validation of the exported H3 Tiny + Steppe workflow.

This validator reads a standalone ComfyUI tree and model files. It does not
start ComfyUI, contact Bridge, submit a prompt, initialize CUDA, or modify
any files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


EXPECTED = {
    "diffusion_models/Sulphur3_10ErosMax_SingularityV2_TriPRISM_TurboFusion_realism_h3tiny17b_w4a8_mixed.safetensors": "3749372e7f2c248dc282b2396d0e79fb193237650cc5897c293a68e946fe6687",
    "text_encoders/qwen3vl_4b_fp8_scaled.safetensors": "54bd5144df0bbc25dd6ccadfcb826b521445a1b06ae5a42570bdd2974ca87094",
    "clip_projections/mmh3-4b-ClipProj-v3.1.safetensors": "0184e5c8d666a131962506d21949c2d8a8c6f33445b7b5e347e9a7e0a5baa819",
    "vae/minimax_h3_video_vae_int8_convrot.safetensors": "52a2c8c73583c86e4f41cdcce3a6ad0ea562987bc0bf3d60a0cef5f5c8e60c0e",
    "vae/minimax_h3_audio_vae_fp32.safetensors": "8e505d95dd1561d47abd43d4238fd40d9bb1ae9e147ed0a4cba778d76ae4db48",
    "latent_upscale_models/steppe_h3_video_259M_4step.safetensors": "1cf8f2460b16106a50d7d87d0640bc1f5e0c6a74612ce6e9a2f11dada689d31c",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--comfy-root", type=Path, required=True)
    parser.add_argument(
        "--workflow",
        type=Path,
        default=Path(__file__).parents[1]
        / "workflows/api/h3-tiny-steppe-quality-4x1.json",
    )
    parser.add_argument("--skip-hashes", action="store_true")
    args = parser.parse_args()

    root = args.comfy_root.resolve()
    workflow = json.loads(args.workflow.read_text(encoding="utf-8"))
    graph = workflow["document"]
    classes = {node["class_type"] for node in graph.values()}
    required_classes = {
        "UNETLoader",
        "CLIPLoader",
        "ClipProjApply",
        "MiniMaxH3ReferenceToVideo",
        "SamplerCustomAdvanced",
        "VAEDecode",
        "VAEDecodeAudio",
        "LTXVSeparateAVLatent",
        "SteppeLoadUpscaler",
        "SteppeUpscaleLatent",
        "CreateVideo",
        "SaveVideo",
    }
    missing_classes = sorted(required_classes - classes)

    model_results = []
    for relative, expected_hash in EXPECTED.items():
        path = root / "models" / relative
        result = {"path": str(path), "exists": path.is_file()}
        if path.is_file() and not args.skip_hashes:
            result["sha256"] = sha256(path)
            result["hash_match"] = result["sha256"] == expected_hash
        model_results.append(result)

    core = root / "comfy_extras/nodes_minimax_h3.py"
    node_files = {
        "core_h3": core,
        "steppe": root / "custom_nodes/ComfyUI-Steppe/nodes.py",
        "clipproj": root / "custom_nodes/ComfyUI-ClipProj/clipproj_nodes.py",
        "kjnodes": root / "custom_nodes/comfyui-kjnodes/nodes/ltxv_nodes.py",
    }
    result = {
        "gpu_execution": False,
        "bridge_dependency": False,
        "workflow": str(args.workflow),
        "h3_steps": graph["144"]["inputs"]["value"],
        "steppe_steps": graph["202"]["inputs"]["steps"],
        "temporal": graph["202"]["inputs"]["temporal"],
        "required_classes_missing": missing_classes,
        "node_source_files": {name: path.is_file() for name, path in node_files.items()},
        "models": model_results,
        "status": "pass"
        if not missing_classes
        and all(item["exists"] and (args.skip_hashes or item["hash_match"]) for item in model_results)
        and all(path.is_file() for path in node_files.values())
        else "fail",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
