# Reproducible dependency manifest

This release contains workflow JSON and documentation only. It does not
redistribute model weights or third-party node packages. Hashes below are the
verified files installed in the reference ComfyUI environment on 2026-12-13.

## Models

| ComfyUI folder | Filename | Immutable source | SHA-256 | License |
|---|---|---|---|---|
| `models/diffusion_models` | `Sulphur3_10ErosMax_SingularityV2_TriPRISM_TurboFusion_realism_h3tiny17b_w4a8_mixed.safetensors` | [OliviaRossi file](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion/blob/777511961b98ff813f34c64f16ce2c4d9c2e6aa7/Sulphur3_10ErosMax_SingularityV2_TriPRISM_TurboFusion_realism_h3tiny17b_w4a8_mixed.safetensors), repository revision `777511961b98ff813f34c64f16ce2c4d9c2e6aa7` | `3749372e7f2c248dc282b2396d0e79fb193237650cc5897c293a68e946fe6687` | MiniMax H3 Community License; derivative upstream terms apply |
| `models/text_encoders` | `qwen3vl_4b_fp8_scaled.safetensors` | [Comfy-Org/Qwen3-VL file](https://huggingface.co/Comfy-Org/Qwen3-VL/blob/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors), file commit `2b461f1` | `54bd5144df0bbc25dd6ccadfcb826b521445a1b06ae5a42570bdd2974ca87094` | Apache-2.0 / Qwen terms |
| `models/clip_projections` | `mmh3-4b-ClipProj-v3.1.safetensors` | [NicoLab28 file](https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3/blob/main/mmh3-4b-ClipProj-v3.1.safetensors), file commit `388c321` | `0184e5c8d666a131962506d21949c2d8a8c6f33445b7b5e347e9a7e0a5baa819` | MIT |
| `models/vae` | `minimax_h3_video_vae_int8_convrot.safetensors` | [Comfy-Org file](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/8bd883dd07e101e219eb3c554cbbc45c255b7b86/vae/minimax_h3_video_vae_int8_convrot.safetensors), repository revision `8bd883dd07e101e219eb3c554cbbc45c255b7b86`, file entry `7a2065e` | `52a2c8c73583c86e4f41cdcce3a6ad0ea562987bc0bf3d60a0cef5f5c8e60c0e` | MiniMax H3 Community License |
| `models/vae` | `minimax_h3_audio_vae_fp32.safetensors` | [Comfy-Org file](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/3f57e8291d2ef846f9a074b1b76d2767db434abe/vae/minimax_h3_audio_vae_fp32.safetensors), file commit `3f57e82` | `8e505d95dd1561d47abd43d4238fd40d9bb1ae9e147ed0a4cba778d76ae4db48` | MiniMax H3 Community License |
| `models/latent_upscale_models` | `steppe_h3_video_259M_4step.safetensors` | [TensorForger file](https://huggingface.co/TensorForger/Steppe-H3-Video/blob/main/steppe_h3_video_259M_4step.safetensors), file commit `f5c27de` | `1cf8f2460b16106a50d7d87d0640bc1f5e0c6a74612ce6e9a2f11dada689d31c` | MiniMax H3 Community License Agreement |

The H3 Tiny file is an OliviaRossi derivative, not the original MiniMax
checkpoint. The repository states that its license inherits MiniMax H3,
upstream source-model, LoRA, and H3-Tiny terms. Do not redistribute it without
separate authorization.

## Software dependencies

| Dependency | Required by | Reference revision | License | Release status |
|---|---|---|---|---|
| ComfyUI core, including native H3 nodes | H3 graph | `v0.39.2`, `3c1b7a17fdf239d35ce98cc777756f572d089795` | Apache-2.0 | Pinned locally |
| [ComfyUI-Steppe](https://github.com/TensorForger/ComfyUI-Steppe) | Steppe nodes | `42e290d3c7d11fe8fec4f3a74e5493027f5e7542`, v1.4.1 | MIT | Pinned locally |
| [ComfyUI-ClipProj](https://github.com/nicolab28/ComfyUI-ClipProj) | `ClipProjApply` | `c01ba8fb8f41b4f2094dbd0b185cdc238fb6134c`, v0.1.13 | MIT | Pinned locally |
| [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) | `PathchSageAttentionKJ` and H3 memory patch | Verified compatible package v1.5.0; `nodes/ltxv_nodes.py` SHA-256 `11286583c56e653dbd57f5e8eda6902c84b759f16b359b3bf0c895b43e6b5364`; Git revision unavailable | GPL-3.0 | Compatible locally; immutable source pin remains recommended |

The `MiniMaxH3ReferenceToVideo`, `MiniMaxH3SigmaShift`, `LTXVSeparateAVLatent`,
`VAEDecodeAudio`, and `CreateVideo` classes are supplied by ComfyUI core or
the installed H3 support stack. The exported graph must be checked against the
target ComfyUI build before use; this repository does not bundle those nodes.

## Deliberately excluded artifacts

The original and filtered Acc8 LoRAs used in some private benchmark receipts
are not included. The filtered artifact is a derived experiment with no
standalone redistribution grant. See `tools/filter_acc8_lora.py` for a
deterministic local reconstruction/verification procedure.
