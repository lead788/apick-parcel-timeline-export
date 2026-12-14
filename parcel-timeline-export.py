#!/usr/bin/env python3
"""배송 이력 타임라인 내보내기 — 운송장 하나의 전체 배송 이력(시각·위치·단계)을 행 단위로 내려받아 클레임 증빙 표를 만듭니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
