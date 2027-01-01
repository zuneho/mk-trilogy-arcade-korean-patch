#!/usr/bin/env python3
"""창 없는 실행 검증: 부팅해 데모 화면을 돌리고 캐멀레온·카멜레온 소개까지 가는지 본다.

    python tools/verify_run.py work/out/mk3trlgy.zip

환경변수 PATCH_CORE 에 mk3trlgy 를 지원하는 FBNeo libretro 코어 경로를 지정한다. Pillow 필요.
화면은 work/verify/ 에 남는다. 글이 한글로 나오는지는 사람이 그 그림으로 확인한다.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRAMES = [2000, 5000, 9000, 14000, 18800, 20300, 23900]


def main() -> int:
    core = os.environ.get("PATCH_CORE")
    if not core or not Path(core).is_file():
        print("PATCH_CORE 에 FBNeo 코어 경로를 지정한다", file=sys.stderr)
        return 1
    base = ROOT / "work" / "verify"
    shutil.rmtree(base, ignore_errors=True)
    rom = base / "system" / "fbneo" / "patched" / "mk3trlgy.zip"
    rom.parent.mkdir(parents=True)
    shutil.copy(sys.argv[1], rom)
    out = base / "shots"
    (base / "save").mkdir()
    # 첫 실행의 설정 화면은 자동 입력(BOT_START~BOT_END)으로 넘긴다
    env = {**os.environ, "BOT_START": "600", "BOT_END": "1500"}
    proc = subprocess.run([sys.executable, str(ROOT / "tools" / "lrhost.py"), core, str(rom), str(base / "system"),
                           str(base / "save"), str(out), ",".join(map(str, FRAMES))],
                          capture_output=True, text=True, errors="replace", env=env, timeout=1800)
    shots = sorted(out.glob("f*.png"))
    distinct = len({p.read_bytes() for p in shots})
    print(f"종료 {proc.returncode}, 화면 {len(shots)}/{len(FRAMES)} 장, 서로 다른 화면 {distinct} 장: {out}")
    return 0 if proc.returncode == 0 and len(shots) == len(FRAMES) and distinct >= 5 else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
