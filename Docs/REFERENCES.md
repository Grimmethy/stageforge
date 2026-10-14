# Reference projects for StageForge

Scouted 2026-10-14. Read for ideas, data models and pitfalls; **check each licence before copying anything.**

- [NomaDamas/CozyClay](https://github.com/NomaDamas/CozyClay): browser previs (Three.js, React Three Fiber, TypeScript, Vite). Rigged characters with IK, rigless "capsule figures" (stand / sit / lie) for blocking, camera moves and shots on a timeline, exports depth and normal conditioning passes. **AGPL-3.0: reference only, do not copy code.** Its capsule figures are the closest thing to our mannequins.
- [Heroesjouney/AIMovieStudiov2](https://github.com/Heroesjouney/AIMovieStudiov2): 3D storyboard with local ComfyUI first, cloud as fallback.
- Regional prompting with regional LoRAs and optional OpenPose (SDXL / Illustrious): <https://civitai.com/models/2657699/silly-all-in-one-multiple-characters-with-regional-loras>
- ComfyUI region nodes: <https://comfy.icu/extension/xela-io__ComfyUI-RegionalPrompting>, <https://comfyai.run/documentation/ComfyCoupleMask>
- Per-character silhouette masks from a posed figure: <https://comfy.icu/extension/mobcat40__ComfyUI-PromptChain> (Pose Studio)
- Per-region reference images: <https://comfy.icu/node/IPAdapterRegionalConditioning> (SD1.5-era; SDXL equivalent unconfirmed)
