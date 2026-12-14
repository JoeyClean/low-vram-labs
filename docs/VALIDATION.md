# Standalone validation plan

This is a CPU/schema plan only. It does not claim that the workflows have
passed an independent GPU runtime test.

## Recommended 4/1 workflow

1. Create a clean ComfyUI checkout using the documented reference version or
   a separately recorded compatible version.
2. Install the pinned Steppe and ClipProj revisions. Install the verified
   KJNodes v1.5.0 package, recording its upstream commit before release.
3. Place the six required model files in the documented ComfyUI folders and
   verify each SHA-256 before starting ComfyUI.
4. Load `workflows/ui/h3-tiny-steppe-quality-4x1.json`.
5. Confirm the native H3 nodes, ClipProj node, KJNodes patches, Steppe nodes,
   model selectors and all graph connections are present.
6. Confirm the graph is configured for four H3 steps, one Steppe spatial step,
   temporal upscale disabled, `res_multistep` / `simple`, 24 FPS, 107 frames,
   and the `reference_image.png` input placeholder.
7. Run a CPU-side API validation or graph serialization check first.
8. Only after separate approval, run one minimal GPU render and record the
   exact ComfyUI commit, node revisions, model hashes, dimensions, frame
   count, wall time, sampler time, Steppe time, VAE time, VRAM and RAM.
9. Compare the receipt only with the 4/1 benchmark cohort. Do not compare it
   directly with the historical 4/4 Steppe cohort or the 2/1 experimental
   cohort.

## Experimental 2/1 workflow

Use only `workflows/experimental/api/h3-tiny-steppe-fast-2x1.json` or its UI
counterpart. Keep it clearly labeled experimental. Record quality, temporal
consistency and full-speed playback separately; the existing evidence is not
quality-equivalent to 4/1.
