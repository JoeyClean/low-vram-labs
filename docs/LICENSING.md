# Release licensing scope

This repository is intended to distribute workflow JSON, documentation,
benchmark observations, and independently written CPU-side tooling. It does
not distribute model weights, VAEs, original LoRAs, filtered LoRAs, generated
media, private assets, credentials, or Bridge code.

## Repository-authored material

The repository's original documentation and tooling are MIT-licensed. The
workflow JSON files are sanitized configuration exports authored for this
release. They contain node names, parameters, connections, and model
filenames; they do not embed model tensors or private paths. Their use still
requires the corresponding ComfyUI and node packages.

The reconstruction and validation tools are independently written and do not
copy implementation code from the model or node repositories. They are
covered by the repository license.

## Third-party terms

The workflow files do not replace or sublicense:

- ComfyUI and its Apache-2.0 terms;
- ComfyUI-Steppe and its MIT terms;
- ComfyUI-ClipProj and its MIT terms;
- ComfyUI-KJNodes and its GPL-3.0 terms;
- Qwen3-VL and its Apache-2.0 terms; or
- MiniMax H3, H3-derived checkpoints, VAEs, and Steppe model terms.

Users must obtain each dependency from an authorized source and comply with
its license. The full dependency and hash record is in
[`DEPENDENCIES.md`](DEPENDENCIES.md).

## Benchmark results

The benchmark document records measured configuration and timing observations.
It does not include model files or generated media and does not grant rights
to redistribute either. Any downstream use of generated outputs remains
subject to the source assets, model licenses, and applicable law.

## Authorization boundary

Individual written MiniMax authorization received on December 3, 2026 is a
private operator authorization. It is not represented as a grant to
downstream users, a redistribution license, or a waiver of third-party terms.
The private record is intentionally excluded from the public repository.
