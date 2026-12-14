# Benchmark evidence

## Hardware and controls

- GPU: NVIDIA GeForce RTX 3080 10 GB
- System RAM: 64 GB
- Frame rate: 24 FPS
- Clip length: 107 frames (about 4.46 seconds)
- H3 checkpoint: Tiny W4A8
- H3 sampler: `res_multistep`, `simple`
- Steppe: H3 259M four-step checkpoint, spatial 2x, temporal disabled
- Video VAE: INT8 ConvRot
- Exported workflows: no LoRA
- Important cohort distinction: the reduced-step timing rows below came from
  the later journal extension with the filtered Acc8 LoRA at strength 1.0;
  they are not matched no-LoRA measurements of these public exports.

## Measured results

The strongest matched short-clip evidence is from the December 13 production
Tiny + Steppe journal. Active wall time excludes queue waiting.

| Scene / configuration | Base → output | H3/Steppe | Wall time | H3 | Steppe | VAE | Peak VRAM |
|---|---|---:|---:|---:|---:|---:|---:|
| Walking | 544x960 → 1088x1920 | 2/1 | 86.40 s | 24.91 s | 4.26 s | 34.12 s | 9,561 MiB ladder peak |
| Walking | 544x960 → 1088x1920 | 4/1 | 107.25 s | 47.51 s | 4.45 s | 34.27 s | 9,561 MiB ladder peak |
| Water | 544x960 → 1088x1920 | 2/1 | 106.66 s | 26.56 s | 5.44 s | 43.36 s | 9,543 MiB |
| Water | 544x960 → 1088x1920 | 4/1 | 132.94 s | 51.24 s | 5.54 s | 43.30 s | 9,543 MiB |
| Grinder | 544x960 → 1088x1920 | 2/1 | 104.29 s | 30.79 s | 5.72 s | 43.56 s | 9,543 MiB |
| Grinder | 544x960 → 1088x1920 | 4/1 | 136.52 s | 61.41 s | 5.60 s | 44.31 s | 9,543 MiB |

The measured 2/1 walking run was 32.5% faster than the measured 4/4 walking
control. The
quality-first 4/1 setting was visually close to the 4/4 control in sampled
frames, while 2/1 was somewhat softer. Full-speed motion/audio review was
incomplete. The 2/1 results are preserved as performance evidence only: visual
quality and temporal consistency were not sufficiently validated across
diverse scenes, so 2/1 is experimental and no quality equivalence to 4/1 is
claimed.

## Limitations

- Results are short-clip measurements on one RTX 3080 and do not establish
  performance for 8 GB cards.
- Peak VRAM values are observed telemetry, not a guaranteed minimum.
- RTX 3080 is close to the 10 GB ceiling at these dimensions; automatic tiling
  and CPU offload behavior may vary with ComfyUI, PyTorch, and node revisions.
- The 2/1 preset is an experimental speed configuration; quality degradation
  must be reviewed per scene.
- Steppe model-load, cache, and warm-state effects were not fully isolated in
  every receipt.
- No 8 GB recommendation is tested. Smaller dimensions and `tiled` mode may be
  reasonable starting points, but they are untested recommendations only.
- System RAM and GPU telemetry are environment-dependent; junction temperature
  was unavailable.

