# Installation

Repository: [JoeyClean/low-vram-labs](https://github.com/JoeyClean/low-vram-labs)

This package contains sanitized ComfyUI workflow exports and CPU-side
reproducibility tools. It does not contain weights, private assets, Bridge
code, credentials, or production configuration.

## 1. ComfyUI and nodes

Install ComfyUI from its [official repository](https://github.com/comfyanonymous/ComfyUI).
The reference environment used ComfyUI `v0.39.2`, commit
`3c1b7a17fdf239d35ce98cc777756f572d089795`.

Install and pin:

```text
https://github.com/TensorForger/ComfyUI-Steppe
42e290d3c7d11fe8fec4f3a74e5493027f5e7542 (v1.4.1, MIT)

https://github.com/nicolab28/ComfyUI-ClipProj
c01ba8fb8f41b4f2094dbd0b185cdc238fb6134c (v0.1.13, MIT)
```

The exported graph also uses `PathchSageAttentionKJ` and
`MiniMaxH3MemoryEfficientSageAttentionPatch` from KJNodes. The reference
installation is compatible with KJNodes v1.5.0; its relevant local source
hash is recorded in `DEPENDENCIES.md`. Publication should still pin the
upstream KJNodes commit. KJNodes is GPL-3.0.

The H3 nodes (`MiniMaxH3ReferenceToVideo`, `MiniMaxH3SigmaShift`, and related
native nodes) are provided by ComfyUI core in the reference build. They are not
bundled here.

## 2. Model files

Use the exact filenames, folders, hashes, sources, and license notes in
[`DEPENDENCIES.md`](DEPENDENCIES.md). Download only from sources for which you
have authorization. Do not redistribute the H3 Tiny derivative, H3 VAEs,
Steppe model, or any derived LoRA without confirming the applicable terms.

Required folders are:

```text
ComfyUI/models/diffusion_models/
ComfyUI/models/text_encoders/
ComfyUI/models/clip_projections/
ComfyUI/models/vae/
ComfyUI/models/latent_upscale_models/
```

The audio VAE is required because the H3 graph exports native audiovisual
latents and creates a video with audio, even though Steppe operates only on
the separated video latent.

## 3. Load a workflow

1. Copy `reference_image.png` into ComfyUI's `input` directory, or change the
   `LoadImage` node to a permitted local filename.
2. Open `workflows/ui/h3-tiny-steppe-quality-4x1.json` in the ComfyUI UI.
3. Confirm every node is present and every model selector resolves.
4. Queue a short CPU/schema check or a separately authorized test before
   attempting a GPU render.

The API equivalent is `workflows/api/h3-tiny-steppe-quality-4x1.json`.
The experimental `workflows/experimental/*-fast-2x1.json` files use two H3
steps and one Steppe step. They are not quality-equivalent to the recommended
configuration.

## 4. Graph contract

The recommended release graph is H3 Tiny at four H3 steps followed by one
spatial Steppe pass. Steppe temporal upscaling is disabled. Audio bypasses the
latent upscaler and is combined after the video latent is decoded.

The H3 sampler uses `res_multistep` and `simple`; the Steppe distilled model
uses one configured step in this release graph. The upstream Steppe guide
supports one to four steps, but the December benchmark contains both one-step
and four-step Steppe cohorts. Do not treat those cohorts as equivalent.

## 5. Filtering the private Acc8 experiment

The benchmark-only filtered Acc8 LoRA is intentionally not shipped. If you
have independent authorization for both source and derived files, run the
CPU-only verifier/reconstructor in
[`tools/filter_acc8_lora.py`](../tools/filter_acc8_lora.py). It expects the
original 528-tensor file and an expected 428-tensor filtered file and removes
only the 100 incompatible AdaLN tensors.
