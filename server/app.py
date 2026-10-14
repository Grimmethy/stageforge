"""StageForge -- Flask backend (STUB: the tab shows the spec and backlog; the planned routes answer 501).

A 3D blockout stage for the Forge family: pose simple humanoid mannequins, place a camera, and export per-camera pose / depth /
per-character mask maps (plus a flat-shaded reference render) for PromptForge and SceneForge. The 3D runs in the browser; this server
stores stage files and renders the exports. It never runs a model itself. Binds 127.0.0.1 only and is embedded as an <iframe> in the
agent-manager dashboard (Forges group).
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, jsonify, send_from_directory  # noqa: E402

_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
WEB_DIR = os.path.join(ROOT, "web")
BACKLOG = os.path.join(ROOT, "Docs", "BACKLOG.md")
PORT = int(os.environ.get("STAGEFORGE_PORT", "7444"))

INFO = {
    "tagline": "A 3D blockout stage: pose mannequins, place a camera, export pose / depth / mask maps",
    "role": "Lets you block a scene in 3D with simple humanoid mannequins (flat colour per character, no detail) and a controllable camera, then exports from that camera, per character: COCO-18 keypoints in the format PromptForge's skeleton ControlNet already takes, a silhouette mask (the character's flat colour region), and a depth map, plus a flat-shaded reference render and the depth order. The image models fill in the species, clothes and style; StageForge only decides where bodies are, how they are posed, and what is in front of what. Fixes the perspective, scale, overlap and stacking problems of a 2D collage and lifts the two-characters-per-image limit when each character is generated from its own map and composited.",
    "phase": "Forge family: shared staging service",
    "port": 7444,
    "consumes": "CharacterForge (character names and colours, read-only), the pose library from StoryForge (as presets, later)",
    "consumed_by": "PromptForge (import a pose / mask), SceneForge (place layers from a stage), StoryForge (name a stage per shot, later)",
    "deps": [
        "Three.js, vendored locally under web/vendor (no CDN: local-first)",
        "PromptForge's skeleton ControlNet (controlnet-openpose-sdxl-1.0, installed) for pose maps; attention-couple-ComfyUI (installed) for per-character regions",
        "A depth ControlNet for SDXL is NOT installed yet; depth export is optional until one is added (a download, needs the owner's go)",
    ],
    "risks": [
        "Pose ControlNets on stylised non-human bodies can lose to the character prompt (seen 2026-10-14 on goat/pig sprites); a 3D pose map does not change that by itself. Spike first.",
        "Posing UX is the cost centre: forward-kinematics sliders are cheap, drag-to-pose inverse kinematics is not.",
        "CozyClay (previs, AGPL-3.0) is reference reading only; do not copy its code into this MIT repo.",
    ],
    "routes": [
        {"method": "GET|POST", "path": "/api/stages", "desc": "list / create stage files (characters, joint rotations, props, ground, cameras) -- 501 until built"},
        {"method": "GET|PUT|DELETE", "path": "/api/stages/<id>", "desc": "one stage file -- 501 until built"},
        {"method": "GET", "path": "/api/stages/<id>/export?camera=<name>", "desc": "per-camera bundle: keypoints (COCO-18, PromptForge skeleton.people), per-character mask PNGs, depth PNG, flat reference render, depth order -- 501 until built"},
    ],
}

app = Flask(__name__, static_folder=None)


@app.after_request
def _no_frame_block(resp):
    # embedded as an <iframe> in the agent-manager dashboard
    resp.headers.pop("X-Frame-Options", None)
    resp.headers["Cache-Control"] = "no-store"
    return resp


def read_backlog():
    out, section = [], None
    if not os.path.exists(BACKLOG):
        return out
    with open(BACKLOG, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("## "):
                section = {"section": line[3:].strip(), "items": []}
                out.append(section)
            m = re.match(r"\s*- \[( |x)\] (.*)", line)
            if m and section is not None:
                section["items"].append({"done": m.group(1) == "x", "text": m.group(2).strip()})
    return out


@app.route("/")
def index():
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/<path:path>")
def static_files(path):
    if path.startswith("api/"):
        return jsonify({"error": "not found"}), 404
    if os.path.isfile(os.path.join(WEB_DIR, path)):
        return send_from_directory(WEB_DIR, path)
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/api/health")
def health():
    return jsonify({"ok": True, "app": "stageforge", "stub": True})


@app.route("/api/stageforge/config")
def config():
    return jsonify({**INFO, "url": os.environ.get("STAGEFORGE_URL", "http://localhost:%d" % PORT), "stub": True})


@app.route("/api/backlog")
def backlog():
    return jsonify(read_backlog())


def _planned():
    return jsonify({"error": "StageForge is a stub: this route is planned, see Docs/PRODUCT_SPEC.md"}), 501


@app.route("/api/stages", methods=["GET", "POST"])
def stages():
    return _planned()


@app.route("/api/stages/<sid>", methods=["GET", "PUT", "DELETE"])
def stage(sid):
    return _planned()


@app.route("/api/stages/<sid>/export")
def stage_export(sid):
    return _planned()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=PORT, threaded=True)
