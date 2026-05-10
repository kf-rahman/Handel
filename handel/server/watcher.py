"""Filesystem watcher: triggers scene reload on .py file changes."""
from __future__ import annotations
import logging
import threading
from pathlib import Path
from typing import Callable

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logger = logging.getLogger(__name__)

_DEBOUNCE_S = 0.15


class _Handler(FileSystemEventHandler):
    def __init__(self, callback: Callable[[], None]):
        self._callback = callback
        self._timer: threading.Timer | None = None
        self._lock = threading.Lock()

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith(".py"):
            self._debounce()

    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith(".py"):
            self._debounce()

    def _debounce(self):
        with self._lock:
            if self._timer:
                self._timer.cancel()
            self._timer = threading.Timer(_DEBOUNCE_S, self._callback)
            self._timer.start()


class SceneWatcher:
    """Watches a scene file and its local imports; calls *on_reload* on any change."""

    def __init__(self, on_reload: Callable[[], None]):
        self._on_reload = on_reload
        self._observer = Observer()
        self._watched_dirs: set[str] = set()
        self._handler = _Handler(on_reload)

    def watch(self, paths: set[Path]) -> None:
        """Add *paths* to the watch set (idempotent)."""
        for p in paths:
            d = str(p.parent)
            if d not in self._watched_dirs:
                self._observer.schedule(self._handler, d, recursive=False)
                self._watched_dirs.add(d)
                logger.debug("Watching %s", d)

    def start(self) -> None:
        self._observer.start()

    def stop(self) -> None:
        self._observer.stop()
        self._observer.join()
