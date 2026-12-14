# Abusive Labs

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

## Important limitation

The H3 Tiny W4A8 checkpoint is an approved local/authorized asset, but its
public download location was not verified in the source records used for this
export. The workflows therefore cannot run independently until that checkpoint
and the other required H3 assets are obtained from an authorized distribution.
See [installation](docs/INSTALL.md) for the complete dependency matrix.

## Publication and license gate

The official MiniMax H3 Community License currently excludes the United States,
the European Union, the United Kingdom, and South Korea from its applicable
territory. This local preparation was not published. Obtain written
authorization through the [MiniMax H3 license request form](https://platform.minimax.io/h3-license)
before publishing H3 workflows, model references, or H3-derived benchmark
outputs from an excluded territory.

## Evidence

The RTX 3080 measurements and limitations are summarized in
[`docs/BENCHMARKS.md`](docs/BENCHMARKS.md). The source configuration is the
validated production workflow `minimax-h3-tiny-steppe-cinematic`, revision
`r20261213T165546-b667af67bd`; the standard Tiny workflow was not modified.

## License

Original repository materials are MIT-licensed. Third-party nodes, model
weights, and model licenses remain separate; see [NOTICE](NOTICE.md).

