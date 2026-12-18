"""Build Sunshine's apps.json from host/games.json.

Each game becomes its own Sunshine app, so Moonlight can start the game directly
instead of showing the whole desktop. Usage:
    python3 host/make_apps.py [games.json] > apps.json
"""
import json
import sys
from pathlib import Path

BASE_APPS = [
    {"name": "Desktop", "image-path": "desktop.png"},
    {
        "name": "Steam Big Picture",
        "cmd": "steam://open/bigpicture",
        "prep-cmd": [{"do": "", "undo": "steam://close/bigpicture"}],
        "auto-detach": True,
        "wait-all": True,
        "image-path": "steam.png",
    },
]


# Where the cover PNGs (host/covers/<steam_id>.png) are copied on the desktop.
COVERS_DIR = r"C:\Program Files\Sunshine\config\covers"


def steam_app(game: dict) -> dict:
    """One Sunshine app that launches a Steam game by its app id."""
    if not str(game.get("name", "")).strip():
        raise ValueError(f"game without a name: {game!r}")
    steam_id = int(game["steam_id"])
    if steam_id <= 0:
        raise ValueError(f"bad steam_id for {game['name']}: {steam_id}")
    return {
        "name": game["name"],
        # Steam owns the game process, so Sunshine just hands the URL over.
        "detached": [f"steam://rungameid/{steam_id}"],
        "image-path": f"{COVERS_DIR}\\{steam_id}.png",
    }


def build(games: list[dict]) -> dict:
    names = [g["name"] for g in games]
    if len(names) != len(set(names)):
        raise ValueError("duplicate game names")
    return {"env": {}, "apps": BASE_APPS + [steam_app(g) for g in games]}


def main(argv: list[str]) -> None:
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name("games.json")
    json.dump(build(json.loads(path.read_text())), sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv)
