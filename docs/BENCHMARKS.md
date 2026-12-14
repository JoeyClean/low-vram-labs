# Benchmark evidence

These measurements are historical evidence from the private December 13
production environment. They are not independent validation of this public
repository. No benchmark media or weights are included.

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

| Job | Configuration | Active wall | H3 | Steppe | Receipt |
|---:|---|---:|---:|---:|---|
| 2541 | walking, recommended 4/1 | 107.25 s | 47.51 s | 4.45 s | `bridgeq-630de1cb28f34a98abea45bbbe0c86a6` |
| 2543 | walking, experimental 2/1 | 86.40 s | 24.91 s | 4.26 s | `bridgeq-84317bddd42e4bdbabeed5252b1cdc84` |
| 2544 | water, recommended 4/1 | 132.94 s | 51.239 s | 5.538 s | `bridgeq-f993181d8e2f4fa1b13ee77f0a9f4ad2` |
| 2545 | water, experimental 2/1 | 106.66 s | 26.555 s | 5.438 s | `bridgeq-d92ee3cb71b64f0e8529d31a69a6a7df` |
| 2546 | grinder, recommended 4/1 | 136.52 s | 61.412 s | 5.596 s | `bridgeq-499cffa1164445d286a23dd3b735c2d2` |
| 2547 | grinder, experimental 2/1 | 104.29 s | 30.786 s | 5.716 s | `bridgeq-fa52972d78d8442abb29b7b2c574a6e8` |

The source record also contains a separate 4/4 cohort, including jobs 2527
and 2528 with the filtered Acc8 LoRA. That cohort is retained as historical
evidence only. It is not the graph exported here.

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
validation remain outstanding.
