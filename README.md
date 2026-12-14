# Low-VRAM Labs

Repository: [JoeyClean/low-vram-labs](https://github.com/JoeyClean/low-vram-labs)

Public, standalone ComfyUI workflow exports for reproducible H3 Tiny video
experiments. The initial release focuses on H3 Tiny W4A8 with Steppe latent
upscaling.

These files are exports, not a replacement for ComfyUI or the required model
licenses. No model weights are included. Copy the workflows into ComfyUI,
install the required custom nodes, download the named checkpoints from their
authorized sources, and place a reference image in the ComfyUI input folder.

## Included workflows

| Workflow | H3 steps | Steppe steps | Intended use |
|---|---:|---:|---|
| `h3-tiny-steppe-quality-4x1` | 4 | 1 | **Recommended** quality-first spatial 2x upscale |
| `experimental/h3-tiny-steppe-fast-2x1` | 2 | 1 | Experimental speed/low-VRAM-oriented spatial 2x upscale |

Both exported variants use 544x960 native generation, 2x spatial Steppe upscale to
1088x1920, 24 FPS, 107 frames, no LoRA, `res_multistep`, `simple`, automatic
Steppe tiling, temporal upscale disabled, and compilation disabled. The 4/1
variant is directly represented in the December 13 measurements. The 2/1
variant is a documented reduced-step configuration from the same benchmark
series, but is not recommended for general production. Its visual quality and
temporal consistency have not been sufficiently validated across diverse
scenes, and no equivalent quality to 4/1 is claimed.

For general use, load the 4/1 files under [`workflows/ui`](workflows/ui) and
use the matching API graph under [`workflows/api`](workflows/api). The 2/1
files are isolated under [`workflows/experimental`](workflows/experimental)
and must be treated as experimental.

## Important limitations

Exact upstream sources and observed hashes are recorded in
[DEPENDENCIES.md](docs/DEPENDENCIES.md). The workflows still require the user
to obtain the model files under the applicable licenses. The KJNodes revision
is pinned by source match, the filtered Acc8 benchmark LoRA is intentionally
omitted, and this package has not been independently validated in a clean
runtime.
See [installation](docs/INSTALL.md) for the setup and release gates.
The standalone CPU/schema validation sequence is in
[VALIDATION.md](docs/VALIDATION.md).

## Publication and license gate

The official MiniMax H3 Community License has territorial and use restrictions.
Individual written authorization received on December 3, 2026 is recorded in
the private licensing assessment, but it does not automatically authorize
downstream users or unrestricted redistribution. Review the applicable
upstream license and authorization before publication.

## Evidence

The RTX 3080 measurements and limitations are summarized in
[`docs/BENCHMARKS.md`](docs/BENCHMARKS.md). The source configuration is the
validated production workflow `minimax-h3-tiny-steppe-cinematic`, revision
`r20261213T165546-b667af67bd`; the standard Tiny workflow was not modified.

## Showcase

The approved sanitized V2 showcase is
[`H3-Steppe-RTX3080-Benchmark.mp4`](showcase/H3-Steppe-RTX3080-Benchmark.mp4).
It is a 2048x1152, 107-frame, 24 FPS H.264/AAC export. Its SHA-256 is
`c5617e3823463de276af153b102f70ab4438fbd615f2f5b30792158727d55681`.

## License

Original repository materials are MIT-licensed. Third-party nodes, model
weights, and model licenses remain separate; see [NOTICE](NOTICE.md).

