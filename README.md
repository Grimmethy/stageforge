# StageForge

A 3D blockout stage for the Forge family: pose simple humanoid mannequins, place a camera, and export pose / depth / per-character mask maps
for PromptForge and SceneForge. `./run.sh` starts it on :7444; Agent Manager embeds it as the Forges tab. See Docs/PRODUCT_SPEC.md.

**Status: stub.** The tab shows the spec and backlog; the planned `/api/stages` routes answer 501.

Tests: `.venv/bin/python -m unittest discover -s test`.
