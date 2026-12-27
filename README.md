# StageForge

A planned 3D stage: pose simple mannequins, place a camera, and hand the pose, depth and character masks to an image model,
so that composition and camera angle are decided by you and not by the prompt.

**Status: a design, not a program yet.** The page shows the spec and backlog; the planned routes answer 501.
Read `Docs/PRODUCT_SPEC.md` for the idea and `Docs/REFERENCES.md` for projects that do parts of it.

`./run.sh` starts the page on http://127.0.0.1:7444. Tests: `.venv/bin/python -m unittest discover -s test`

## Part of a family
Each tool is its own small Flask app with a browser page, and also opens as a tab in Agent Manager's dashboard.
PromptForge (stills) -> SceneForge (layered scenes) -> VideoForge (moving clips) -> CutForge (the finished film).
StageForge (3D staging) and VoiceForge (voice, music, sound) are planned pieces.

MIT licence. The models and their weights have their own licences: check those before you use the output commercially.
