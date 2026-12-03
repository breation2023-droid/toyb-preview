#!/usr/bin/env python3
"""공개 빌드 — 내부 전용 블록을 코드에서 제외하고 검사를 통과한 파일만 내보낸다.

원본에 `INT-START` / `INT-END` 주석으로 표시된 블록은 공개 빌드에서 통째로 제거된다.
표시가 없더라도 `tools/check_public.py` 의 내부 토큰 검사가 1건이라도 있으면 빌드는 실패한다.

사용:
    python3 tools/build_public.py <source.html> <dist.html>
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def strip_internal(text: str) -> str:
    return re.sub(r"/\*\s*INT-START\s*\*/.*?/\*\s*INT-END\s*\*/", "", text, flags=re.S)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src, dist = Path(sys.argv[1]), Path(sys.argv[2])
    text = src.read_text(encoding="utf-8")
    out = strip_internal(text)
    dist.write_text(out, encoding="utf-8")
    rc = subprocess.call([sys.executable, str(HERE / "check_public.py"), str(dist)])
    if rc != 0:
        dist.unlink(missing_ok=True)
        print("BUILD FAILED — internal tokens remain. dist removed.")
        return 1
    print(f"BUILD OK — {dist} ({dist.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
