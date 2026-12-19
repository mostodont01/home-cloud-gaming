import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "host"))
import make_apps  # noqa: E402


def test_game_becomes_steam_url_app():
    app = make_apps.game_app({"name": "Satisfactory", "steam_id": 526870})
    assert app["name"] == "Satisfactory"
    assert app["detached"] == ["steam://rungameid/526870"]
    assert app["image-path"].endswith("\\covers\\526870.png")


def test_epic_game_becomes_launcher_url_app():
    app = make_apps.game_app({"name": "GTA", "epic_id": "ns:item:app", "cover": "gta"})
    assert app["detached"] == ["com.epicgames.launcher://apps/ns%3Aitem%3Aapp?action=launch&silent=true"]
    assert app["image-path"].endswith("\\covers\\gta.png")


@pytest.mark.parametrize("ids", [{}, {"epic_id": "only-one"}, {"epic_id": "a:b:c", "steam_id": 1}])
def test_rejects_missing_bad_or_double_ids(ids):
    with pytest.raises(ValueError):
        make_apps.game_app({"name": "A", "cover": "a", **ids})


def test_every_shipped_game_has_a_cover():
    host = Path(make_apps.__file__).parent
    for g in json.loads((host / "games.json").read_text()):
        assert (host / "covers" / f"{make_apps.cover_name(g)}.png").is_file(), g["name"]


def test_keeps_desktop_and_big_picture_first():
    names = [a["name"] for a in make_apps.build([{"name": "X", "steam_id": 1}])["apps"]]
    assert names == ["Desktop", "Steam Big Picture", "X"]


@pytest.mark.parametrize("game", [{"name": "", "steam_id": 1}, {"name": "A", "steam_id": 0}])
def test_rejects_bad_games(game):
    with pytest.raises(ValueError):
        make_apps.game_app(game)


def test_rejects_duplicates():
    with pytest.raises(ValueError):
        make_apps.build([{"name": "A", "steam_id": 1}, {"name": "A", "steam_id": 2}])


def test_shipped_game_list_builds():
    games = json.loads((Path(make_apps.__file__).with_name("games.json")).read_text())
    assert len(make_apps.build(games)["apps"]) == len(games) + 2
