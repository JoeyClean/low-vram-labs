# Installation

These instructions assume a normal ComfyUI installation. They do not require
AI-GPU-Bridge, VideoFactory, MCP, Bridge credentials, or private filesystem
paths.

## 1. Install ComfyUI

Install ComfyUI using its [official repository](https://github.com/comfyanonymous/ComfyUI)
and start it once so the `input`, `models`, and `custom_nodes` directories are
created.

## 2. Install required custom nodes

Install the exact Steppe node revision used for the validated configuration:

```text
Repository: https://github.com/TensorForger/ComfyUI-Steppe
Revision: 42e290d3c7d11fe8fec4f3a74e5493027f5e7542 (v1.4.1)
License: MIT
```

The H3 graph also requires the MiniMax H3 ComfyUI nodes that provide
`MiniMaxH3ReferenceToVideo`, `MiniMaxH3SigmaShift`,
`MiniMaxH3MemoryEfficientSageAttentionPatch`, `PathchSageAttentionKJ`,
`LTXVSeparateAVLatent`, `VAEDecodeAudio`, and `CreateVideo`. Their exact
source/revision was not captured as a redistributable dependency in the
benchmark receipt. Verify these node names are present before running.

## 3. Download model files

Place files in the standard ComfyUI model folders. Do not commit weights to
this repository.

| File | Purpose | Source / status |
|---|---|---|
| `Sulphur3_10ErosMax_SingularityV2_TriPRISM_TurboFusion_realism_h3tiny17b_w4a8_mixed.safetensors` | H3 Tiny W4A8 checkpoint | Approved asset; a public authorized URL was not verified in the source records. Obtain from the authorized distributor. |
| `qwen3vl_4b_fp8_scaled.safetensors` | Qwen3VL 4B FP8 encoder | Existing H3 asset; obtain from the authorized H3 distribution. |
| `mmh3-4b-ClipProj-v3.1.safetensors` | H3 4B projection | Existing H3 asset; obtain from the authorized H3 distribution. |
| `minimax_h3_video_vae_int8_convrot.safetensors` | INT8 ConvRot video VAE | Existing H3 asset; obtain from the authorized H3 distribution. |
| `minimax_h3_audio_vae_fp32.safetensors` | H3 audio VAE | Existing H3 asset; obtain from the authorized H3 distribution. |
| `steppe_h3_video_259M_4step.safetensors` | Steppe H3 latent upscaler | [TensorForger/Steppe-H3-Video](https://huggingface.co/TensorForger/Steppe-H3-Video); SHA-256 `1CF8F2460B16106A50D7D87D0640BC1F5E0C6A74612CE6E9A2F11DADA689D31C`; MiniMax H3 Community License. |

The Steppe node can download its model on first use, but verify the hash before
relying on it. Review every H3 model's original license before redistribution
or commercial use.

The official H3 source is [MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)
and its [Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE).
An exact-name community mirror for the Tiny W4A8 file was located at
[OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion),
but its provenance and redistribution authorization were not independently
verified; do not treat it as an approved source. The exact scaled Qwen3VL,
ClipProj, and INT8 ConvRot artifacts also require an authorized H3 distribution.

The official license names the United States, European Union, United Kingdom,
and South Korea as excluded territories. If operating in one of them, stop at
the local preparation stage and obtain authorization using the
[license request form](https://platform.minimax.io/h3-license). This repository
does not host H3 weights or benchmark media.

## 4. Add a reference image

Copy a permitted image to ComfyUI's `input` folder and rename it
`reference_image.png`, or edit the `LoadImage` node after opening the workflow.
The public exports intentionally contain only this placeholder filename.

## 5. Load and validate

Open the recommended 4/1 file from `workflows/ui` in ComfyUI. The 2/1 files
under `workflows/experimental` are not general-production recommendations.
Confirm that all nodes are found,
all model selectors resolve, and the reference image is connected before
queueing. Start with a short clip and inspect full-speed video and audio; the
fast preset is not claimed to be quality-equivalent to the quality preset.

