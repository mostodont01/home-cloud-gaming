"""Build Sunshine's apps.json from host/games.json.

Each game becomes its own Sunshine app, so Moonlight can start the game directly
instead of showing the whole desktop. Usage:
    python3 host/make_apps.py [games.json] > apps.json
"""
import json
import re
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


# Where the cover PNGs (host/covers/<cover>.png) are copied on the desktop.
COVERS_DIR = r"C:\Program Files\Sunshine\config\covers"


def launch_url(game: dict) -> str:
    """The address that starts the game through the store that owns it."""
    if ("steam_id" in game) == ("epic_id" in game):
        raise ValueError(f"{game['name']} needs either steam_id or epic_id")
    if "steam_id" in game:
        steam_id = int(game["steam_id"])
        if steam_id <= 0:
            raise ValueError(f"bad steam_id for {game['name']}: {steam_id}")
        return f"steam://rungameid/{steam_id}"
    # namespace:item:app, as in the desktop shortcut that Epic creates.
    if not re.fullmatch(r"\w+:\w+:\w+", game["epic_id"]):
        raise ValueError(f"bad epic_id for {game['name']}: {game['epic_id']}")
    path = game["epic_id"].replace(":", "%3A")
    return f"com.epicgames.launcher://apps/{path}?action=launch&silent=true"


def cover_name(game: dict) -> str:
    """Cover file name without .png: the Steam id unless the game sets its own."""
    return str(game.get("cover") or game["steam_id"])


def game_app(game: dict) -> dict:
    """One Sunshine app that launches a game through Steam or Epic."""
    if not str(game.get("name", "")).strip():
        raise ValueError(f"game without a name: {game!r}")
    return {
        "name": game["name"],
        # The store owns the game process, so Sunshine just hands the URL over.
        "detached": [launch_url(game)],
        "image-path": f"{COVERS_DIR}\\{cover_name(game)}.png",
    }


def build(games: list[dict]) -> dict:
    names = [g["name"] for g in games]
    if len(names) != len(set(names)):
        raise ValueError("duplicate game names")
    return {"env": {}, "apps": BASE_APPS + [game_app(g) for g in games]}


def main(argv: list[str]) -> None:
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name("games.json")
    json.dump(build(json.loads(path.read_text())), sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv)
