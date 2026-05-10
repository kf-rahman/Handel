"""Flask preview server with WebSocket hot-reload."""
from __future__ import annotations
import json
import logging
import threading
from pathlib import Path
from typing import Any

from flask import Flask, request, send_from_directory, Response

logger = logging.getLogger(__name__)

_STATIC = Path(__file__).parent / "static"

app = Flask(__name__, static_folder=str(_STATIC), static_url_path="/static")
app.config["SECRET_KEY"] = "pixelreel-dev"

# ---------------------------------------------------------------------------
# Shared state (protected by _lock)
# ---------------------------------------------------------------------------

_state: dict[str, Any] = {
    "scene": None,
    "scene_file": None,
    "scale": 4,
}
_lock = threading.Lock()

# WebSocket client set
_ws_clients: set = set()
_ws_lock = threading.Lock()


# ---------------------------------------------------------------------------
# Scene helpers
# ---------------------------------------------------------------------------

def init_server(scene_file: str, scale: int = 4) -> None:
    """Load the initial scene. Called once before app.run()."""
    from pixelreel._scene_loader import load_scene_with_deps
    from pixelreel.server.watcher import SceneWatcher

    with _lock:
        _state["scene_file"] = scene_file
        _state["scale"] = scale
        scene, deps = load_scene_with_deps(scene_file)
        _state["scene"] = scene

    watcher = SceneWatcher(on_reload=_reload)
    watcher.watch(deps)
    watcher.start()
    logger.info("Watching %d file(s) for changes", len(deps))


def _reload() -> None:
    """Reload the scene module and broadcast to all WebSocket clients."""
    from pixelreel._scene_loader import load_scene_with_deps

    scene_file = _state["scene_file"]
    try:
        scene, deps = load_scene_with_deps(scene_file)
        with _lock:
            _state["scene"] = scene
        logger.info("Reloaded %s", scene_file)
    except Exception as exc:
        logger.error("Reload error: %s", exc)
        return

    _broadcast({"type": "reload"})


def _broadcast(msg: dict) -> None:
    payload = json.dumps(msg)
    with _ws_lock:
        dead: set = set()
        for ws in _ws_clients:
            try:
                ws.send(payload)
            except Exception:
                dead.add(ws)
        _ws_clients.difference_update(dead)


def _current_scene():
    with _lock:
        return _state["scene"]


# ---------------------------------------------------------------------------
# HTTP routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return send_from_directory(str(_STATIC), "index.html")


@app.route("/api/meta")
def api_meta():
    scene = _current_scene()
    return {
        "name": scene.name,
        "duration": scene.duration,
        "fps": scene.fps,
        "w": scene.canvas_w * _state["scale"],
        "h": scene.canvas_h * _state["scale"],
        "total_frames": scene.total_frames,
    }


@app.route("/api/frame")
def api_frame():
    scene = _current_scene()
    try:
        t = float(request.args.get("t", 0))
    except ValueError:
        t = 0.0
    t = max(0.0, min(t, scene.duration))

    frame = scene.render_frame(t)
    png = frame.to_upscaled_png_bytes(_state["scale"])
    return Response(png, mimetype="image/png")


@app.route("/api/export", methods=["POST"])
def api_export():
    from pixelreel.export.mp4 import export_mp4

    scene = _current_scene()

    def _run():
        try:
            dest = export_mp4(scene, scale=_state["scale"])
            logger.info("Export complete: %s", dest)
        except Exception as exc:
            logger.error("Export failed: %s", exc)

    threading.Thread(target=_run, daemon=True).start()
    return {"status": "exporting", "out": f"clips/{scene.name}.mp4"}


# ---------------------------------------------------------------------------
# WebSocket route
# ---------------------------------------------------------------------------

@app.route("/ws")
def ws_endpoint():
    from simple_websocket import Server, ConnectionClosed

    try:
        ws = Server.accept(request.environ)
    except Exception:
        return "WebSocket upgrade required", 400

    with _ws_lock:
        _ws_clients.add(ws)
    logger.debug("WebSocket client connected (%d total)", len(_ws_clients))

    try:
        while True:
            ws.receive()  # keep-alive; client sends nothing
    except ConnectionClosed:
        pass
    finally:
        with _ws_lock:
            _ws_clients.discard(ws)
        logger.debug("WebSocket client disconnected")

    return ""
