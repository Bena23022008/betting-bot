"""Samoučení z vlastních vyhodnocených noh (data/calib_legs.json → cache/calib_legs.json).

adjust(p, kategorie) vynásobí šanci opravou z bilance: když nám třeba „karty celkem více“ vycházejí méně často,
než jsme čekali, šance se u dalších tipů sníží; když „karty celkem méně“ vycházejí víc, mírně se zvýší.
Oprava je jemná (s málo nohama skoro nic) a omezená na 0,80–1,15 (viz bilance_web.py).
"""
import json
import os

_CACHE = {}


def table():
    if "t" not in _CACHE:
        path = os.path.join(os.environ.get("BOT_CACHE_DIR", "cache"), "calib_legs.json")
        try:
            _CACHE["t"] = json.load(open(path, encoding="utf-8"))
            print(f"  samoučení: opravy pro {len(_CACHE['t'])} typů sázek z vlastní bilance")
        except (OSError, ValueError):
            _CACHE["t"] = {}
    return _CACHE["t"]


def factor(cat):
    return float((table().get(cat) or {}).get("factor") or 1.0)


def flag(cat):
    return (table().get(cat) or {}).get("flag") or ""


def adjust(p, cat, cap=0.97):
    return max(0.01, min(cap, p * factor(cat)))


# názvy trhů z props.py → kategorie bilance
PROPS_CAT = {"1+ střela na branku": "hráč střely na bránu více", "2+ střely na branku": "hráč střely na bránu více",
             "3+ střely": "hráč střely více", "Gól": "hráč gól více"}
