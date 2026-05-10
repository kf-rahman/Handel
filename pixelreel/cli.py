"""pixelreel CLI — entry point for all commands."""
from __future__ import annotations
import logging
import sys
from pathlib import Path

import click

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)


@click.group()
def cli() -> None:
    """pixelreel — pixel art animation library."""


@cli.command()
@click.argument("scene_file")
@click.option(
    "--format", "fmt",
    default="mp4",
    type=click.Choice(["png", "png-sequence", "mp4", "gif", "webm", "prores"]),
    show_default=True,
    help="Output format.",
)
@click.option("--fps", default=24, show_default=True, help="Frames per second.")
@click.option("--scale", default=4, show_default=True, help="Pixel upscale factor.")
@click.option("--out", default=None, help="Output path (default: clips/<name>.<ext>).")
@click.option("--crf", default=18, show_default=True, help="Video CRF quality (MP4/WebM).")
@click.option("--alpha", is_flag=True, help="Transparent background (forces prores format).")
def export(
    scene_file: str,
    fmt: str,
    fps: int,
    scale: int,
    out: str | None,
    crf: int,
    alpha: bool,
) -> None:
    """Render SCENE_FILE to the chosen format."""
    from pixelreel._scene_loader import load_scene

    if alpha:
        fmt = "prores"

    scene = load_scene(scene_file)
    scene.fps = fps

    if fmt == "png":
        from pixelreel.export.png_sequence import export_png
        dest = export_png(scene, out_path=out, scale=scale)
        click.echo(f"Wrote {dest}")

    elif fmt == "png-sequence":
        from pixelreel.export.png_sequence import export_png_sequence
        paths = export_png_sequence(scene, out_dir=out, scale=scale)
        click.echo(f"Wrote {len(paths)} frames to {Path(paths[0]).parent}")

    elif fmt == "mp4":
        from pixelreel.export.mp4 import export_mp4
        dest = export_mp4(scene, out_path=out, scale=scale, crf=crf, fps=fps)
        click.echo(f"Wrote {dest}")

    elif fmt == "gif":
        from pixelreel.export.gif import export_gif
        dest = export_gif(scene, out_path=out, scale=scale, fps=fps)
        click.echo(f"Wrote {dest}")

    elif fmt == "prores":
        from pixelreel.export.prores import export_prores
        dest = export_prores(scene, out_path=out, scale=scale, fps=fps)
        click.echo(f"Wrote {dest}")

    else:
        click.echo(f"Format '{fmt}' is not yet implemented.", err=True)
        sys.exit(1)


@cli.command()
@click.argument("scene_file")
@click.option("--port", default=5173, show_default=True, help="Port to listen on.")
@click.option("--scale", default=4, show_default=True, help="Pixel upscale factor.")
@click.option("--no-browser", is_flag=True, help="Do not open the browser automatically.")
def preview(scene_file: str, port: int, scale: int, no_browser: bool) -> None:
    """Start the live preview server for SCENE_FILE."""
    import webbrowser
    from pixelreel.server.app import app, init_server

    init_server(scene_file, scale=scale)
    url = f"http://localhost:{port}"
    click.echo(f"Preview → {url}  (Ctrl+C to quit)")
    if not no_browser:
        webbrowser.open(url)
    app.run(host="0.0.0.0", port=port, threaded=True, use_reloader=False)


@cli.command("list")
@click.argument("scenes_dir", default="scenes")
def list_scenes(scenes_dir: str) -> None:
    """List all scene files under SCENES_DIR."""
    root = Path(scenes_dir)
    if not root.is_dir():
        click.echo(f"Directory not found: {scenes_dir}", err=True)
        sys.exit(1)
    files = sorted(root.glob("**/*.py"))
    if not files:
        click.echo("No scene files found.")
    for f in files:
        click.echo(f)


@cli.command()
@click.argument("scene_file")
def new(scene_file: str) -> None:
    """Scaffold a blank scene file at SCENE_FILE."""
    dest = Path(scene_file)
    if dest.exists():
        click.echo(f"{scene_file} already exists.", err=True)
        sys.exit(1)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        "from pixelreel import Scene\n\n"
        f'scene = Scene(name="{dest.stem}", duration=2.0)\n'
    )
    click.echo(f"Created {dest}")


if __name__ == "__main__":
    cli()
