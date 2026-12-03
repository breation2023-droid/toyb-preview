#!/usr/bin/env python3
"""공개 번들 검사 — 내부 전용 코드·데이터·문구가 0건인지 확인한다.

사용: python3 tools/check_public.py [index.html]
"""
import re
import sys

TOKENS = [
    "본사 관제", "화면 지도", "116개 화면", "내부 정본", "내부 전용", "자체 검증",
    "원가", "실사", "기술 감사", "과금 구조", "공헌이익", "마진", "투자자",
    "selftest", "runSelftest", "mapBody", "journeyBody", "TOYB_LEDGER",
    "hqToggle", "hqApprove", "hqSwitch", "개발자 도구", "고객 여정 10단계",
    "정본 116", "INTERNAL", "internal-only",
]


def strip_binary(text: str) -> str:
    text = re.sub(r"data:[^\"')\s]{80,}", "DATA_URI", text)
    return text


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "index.html"
    raw = open(path, encoding="utf-8").read()
    body = strip_binary(raw)
    hits = []
    for token in TOKENS:
        n = body.count(token)
        if n:
            i = body.find(token)
            hits.append((token, n, body[max(0, i - 60):i + 60].replace("\n", " ")))
    print(f"file: {path}")
    print(f"bytes: {len(raw)}  scanned: {len(body)}")
    if not hits:
        print("internal tokens: 0")
        return 0
    print(f"internal tokens: {len(hits)} kinds")
    for token, n, ctx in hits:
        print(f"  - {token} x{n}: …{ctx}…")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
