# StageForge: product spec

Agreed with the owner 2026-10-14. A **shared staging service** for the Forge family: block a scene in 3D with simple humanoid
mannequins and a controllable camera, then export maps from that camera for the image models. It is its own repo and plugin (port 7444,
Forges tab) because both PromptForge and SceneForge (and later StoryForge) want to use it.

## Why

The 2D tools cannot place several characters believably. PromptForge renders at most two characters per image, and SceneForge's collage of
cut-out sprites needs hand-tuned x / y / size / stacking to avoid the cardboard-standee look. A 3D stage gets perspective, relative scale,
overlap and "who is in front" right by construction, and gives each character its own pose map and mask so characters can be generated
one at a time and composited.

## Decisions (owner, 2026-10-14)

- **Mannequins are humanoid only** at first. Pigs, goats and other species come later; the image model fills in species, clothes and style.
- **Characters are simple shapes and flat colours.** One colour per character. That render doubles as the per-character mask (regional
  prompting regions, compositing masks) and as a blockout reference for the model.
- **Separate repo and plugin**, usable from PromptForge and SceneForge. Never calls a model itself (house rule); it stores stage files and
  renders exports. The 3D runs in the browser (Three.js, vendored, no CDN).

## Contract (planned, all 501 until built)

- `GET|POST /api/stages`, `GET|PUT|DELETE /api/stages/<id>`: a stage file = characters (id, CharacterForge name, flat colour, joint
  rotations, position), props, ground plane, cameras (name, position, target, fov).
- `GET /api/stages/<id>/export?camera=<name>`: a bundle for that camera: per character COCO-18 keypoints in PromptForge's
  `skeleton.people` format (normalised 0..1, y down, in the order of `storyforge/server/core/poses.py`), a silhouette mask PNG, a depth PNG,
  one flat-shaded reference render, and the characters' depth order (nearest first).
- Consumers: PromptForge gets "import pose / mask from a stage"; SceneForge gets "place layers from a stage" (x, y, size and stacking from
  the camera projection); StoryForge can later name a stage per shot.

## What exists today that this builds on

- PromptForge turns `skeleton.people` into ControlNet guidance (`controlnet-openpose-sdxl-1.0` is installed in ComfyUI).
- `attention-couple-ComfyUI` and `comfyui_controlnet_aux` are installed, so per-character regions can drive regional prompts.
- NOT installed: an SDXL **depth** ControlNet. Depth export is optional until one is added (a download, needs the owner's go).

## Risks

- Pose ControlNets on stylised non-human bodies can lose to the character prompt (seen on the goat and pig sprites, 2026-10-14). A 3D pose
  map does not change that by itself, so **spike before building**: pose + mask for three mannequins through ComfyUI.
- Posing UX is the cost centre: forward-kinematics sliders are cheap; drag-to-pose inverse kinematics is not.
- Licences: CozyClay is AGPL-3.0 (reference reading only, never copy code into this MIT repo); check every Three.js asset and mannequin
  model before vendoring.
