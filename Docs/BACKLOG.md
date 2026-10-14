# StageForge backlog

Shown in the dashboard tab. `- [ ]` open, `- [x]` done. Edit this file; the tab reads it.

## Next
- [ ] Spike (no repo code): pose + flat-colour mask for three humanoid mannequins from a throwaway Three.js page, run through ComfyUI via PromptForge's skeleton path; see whether the model honours it on pigs and goats
- [ ] Blockout viewer: Three.js scene, ground plane, orbit camera, capsule/box humanoid mannequin with ~15 joints, forward-kinematics sliders and rotation gizmos, one flat colour per character
- [ ] Stage files: `/api/stages` CRUD (characters, joint rotations, props, ground, cameras)
- [ ] Export per camera: COCO-18 keypoints (PromptForge `skeleton.people`), per-character mask PNGs, depth PNG, flat reference render, depth order
- [ ] PromptForge: "import pose / mask from a stage"
- [ ] SceneForge: "place layers from a stage" (x, y, size, stacking from the camera projection)
- [ ] Pose presets from StoryForge's 2D library (club_swing, kick, curled_ground, whip_over_cower...) as 3D poses
- [ ] Props (club) and a ground-contact helper

## Later
- [ ] Inverse-kinematics drag-to-pose
- [ ] Species bodies (pig, goat): snout, horns, hooves, tail
- [ ] Depth ControlNet for SDXL (a download; ask first) and a depth export that uses it
- [ ] Camera moves (depth sequences for VideoForge image-to-video)

## Done
- [x] Repo, stub server on :7444, Forges tab, spec and backlog
