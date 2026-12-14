# Benchmark evidence

These measurements are historical evidence from the private December 13
production environment. They are not independent validation of this public
repository. Model weights and private input assets are not included. The
approved sanitized V2 output is included separately in
[`../showcase/H3-Steppe-RTX3080-Benchmark.mp4`](../showcase/H3-Steppe-RTX3080-Benchmark.mp4).

## Reference controls

- RTX 3080 10 GB, 64 GB system RAM
- 107 frames at 24 FPS, 544x960 base and 1088x1920 Steppe output
- H3 Tiny W4A8, `res_multistep` / `simple`
- INT8 ConvRot video VAE and FP32 audio VAE
- Spatial Steppe only; temporal upscale disabled

## Configuration reconciliation

The public recommended workflow is **4 H3 steps + 1 Steppe step (4/1)**.
The experimental workflow is **2 H3 steps + 1 Steppe step (2/1)**.

The earlier December 13 rows for jobs 2520–2530 used **four Steppe spatial
steps**, not one. Those rows must not be presented as direct 4/1 evidence.
Later matched rows recorded 4/1 and 2/1 configurations:

| Job | Configuration | Active wall | H3 | Steppe |
|---:|---|---:|---:|---:|
| 2541 | walking, recommended 4/1 | 107.25 s | 47.51 s | 4.45 s |
| 2543 | walking, experimental 2/1 | 86.40 s | 24.91 s | 4.26 s |
| 2544 | water, recommended 4/1 | 132.94 s | 51.239 s | 5.538 s |
| 2545 | water, experimental 2/1 | 106.66 s | 26.555 s | 5.438 s |
| 2546 | grinder, recommended 4/1 | 136.52 s | 61.412 s | 5.596 s |
| 2547 | grinder, experimental 2/1 | 104.29 s | 30.786 s | 5.716 s |

Private queue receipt identifiers are intentionally omitted from this public
summary; the V2/V3 table below uses original artifact hashes as the durable
association key.

The source record also contains a separate 4/4 cohort, including jobs 2527
and 2528 with the filtered Acc8 LoRA. That cohort is retained as historical
evidence only. It is not the graph exported here.

## Approved showcase and extreme-camera telemetry

The following rows are tied to their original artifacts by artifact SHA-256.
The native graph generated 1024x576 frames; one spatial Steppe pass produced
the 2048x1152 showcase resolution. Both runs used the same H3 Tiny W4A8
workflow revision, H3 `res_multistep` / `simple`, four H3 steps, one Steppe
step, spatial upscale enabled, and temporal upscale disabled.

### Exact exported and showcase settings

- Exported 4/1 default: H3 native `544x960`, Steppe output `1088x1920`;
  107 frames at 24 FPS; H3 `4` steps; Steppe `1` step; sampler
  `res_multistep`; scheduler `simple`; Steppe guidance `1`; Steppe `hff=-1`;
  spatial `true`; temporal `false`; seed `9000284`; no LoRA; compilation
  disabled; automatic Steppe tiling.
- Approved V2/V3 benchmark override: H3 native `1024x576`, Steppe output
  `2048x1152`; 107 frames at 24 FPS; the same sampler, scheduler, step
  counts, seed, and Steppe settings. The benchmark graph used a 4.45-second
  duration override. The exported graph does not expose a separate CFG input;
  do not infer one from these receipts.
- The showcase is the sanitized V2 output. V3 is a separate extreme-camera
  artifact and its telemetry is reported separately below.

| Artifact | Original artifact SHA-256 | Native exec | Pre-sampler | Sampler | Post-sampler / registration | Peak dedicated VRAM | Peak process shared GPU memory | Peak system RAM used | Peak GPU utilization | Peak power | GPU energy | Output |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| V2 approved showcase, sequence 2573 | `e27b8c0ff60e071bf95c6b439af066f0b47f2c578f50c917c41666ee438eb359` | 89.613 s | 12.043 s | 27.404 s | Not separately captured | 9,459 MiB | 4,749,099,008 B | 34,334,912,512 B | 100% | 277.29 W | 6.142350 Wh | 2048x1152, 107 frames, 24 FPS |
| V3 extreme-camera, sequence 2574 | `453b80776d932cba7c7cbf76c31495c771063c157e65294b8b53007477ef662d` | 88.150 s | 12.275 s | 27.533 s | Not separately captured | 9,555 MiB | 4,749,099,008 B | 37,292,892,160 B | 100% | 279.19 W | 6.135473 Wh | 2048x1152, 107 frames, 24 FPS |

`Peak process shared GPU memory` is the WDDM process-shared allocation, not a
claim about physical VRAM offload. The telemetry collector reported shared
GPU memory through WDDM; NVIDIA's dedicated-memory collector does not expose a
shared-memory total. GPU energy is sampled GPU energy, not whole-workstation
energy. Junction temperature was unavailable on this RTX 3080 setup.

The V2 sanitized showcase SHA-256 is
`c5617e3823463de276af153b102f70ab4438fbd615f2f5b30792158727d55681`.
The sanitization preserved encoded stream hashes while removing workflow and
identifying metadata; the original V2 artifact remains outside this release.

### Wall-clock and cold/warm qualification

The durable telemetry records execution wall time from `execution_start` to
`execution_success`. The adjacent same-workflow run preceding V2 measured
95.737 s, V2 measured 89.613 s, and V3 measured 88.150 s. The receipts do not
record a controlled cold/warm cache-state flag, so these are reported as
measured run-order values, not as cold or warm measurements. A future cold/
warm benchmark must explicitly control process, model-cache and allocator
state before making that comparison.

## Interpretation

The 4/1 configuration is the intended quality-first release preset, subject to
independent runtime validation. The 2/1 configuration is explicitly
experimental: it was faster, but sampled-frame review found softness and
temporal consistency was not validated across diverse scenes. No claim of
quality equivalence is made.

The benchmark receipts and exported graph differ in one important respect:
the private 4/4 cohort used the filtered Acc8 LoRA, while the public exports
use no LoRA. The Acc8 files are not included and cannot be silently inferred
from these workflows.

## Resource limitations

The reference runs approached the RTX 3080 10 GB VRAM ceiling. Peak VRAM,
system RAM, cache state, ComfyUI revision, and node revisions can change
results. Full-speed motion/audio review and independent standalone runtime
validation remain outstanding. The public showcase is a sanitized copy of V2,
not V3; V3 telemetry is never attributed to the showcase.
