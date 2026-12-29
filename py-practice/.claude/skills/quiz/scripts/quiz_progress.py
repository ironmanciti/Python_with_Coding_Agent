# 퀴즈 진행 상황 저장 도구 (quiz 스킬이 중단한 곳부터 이어서 풀 때 사용)
# 실행:
#   python .claude/skills/quiz/scripts/quiz_progress.py show 3                                  저장된 진행 상황을 JSON으로 출력
#   python .claude/skills/quiz/scripts/quiz_progress.py save 3 --next 3 --attempt 0 --results O,R,X   진행 상황 저장
#   python .claude/skills/quiz/scripts/quiz_progress.py clear 3                                 진행 상황 삭제
#
# results 기호: O = 첫 시도에 정답, R = 두 번째 시도에 정답, X = 두 번 틀림, P = 풀지 않고 통과
# next: 지금 풀 문제의 순번(0부터). attempt: 그 문제에서 이미 틀린 횟수(0 또는 1)
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PROGRESS_DIR = ROOT / ".quiz-progress"
QUIZ_DIR = ROOT / "quizzes"
RESULT_CODES = ["O", "R", "X", "P"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def normalize_section(value: str) -> str:
    """ "3", "03", "섹션 3" 같은 입력을 "03"으로 바꿉니다."""
    m = re.search(r"\d{1,2}", str(value or ""))
    if not m:
        raise ValueError(f'섹션 번호가 잘못됨: "{value}"')
    return f"{int(m.group()):02d}"


def load_quiz(section: str) -> dict:
    file = QUIZ_DIR / f"section{section}.json"
    if not file.exists():
        raise ValueError(f"섹션 {int(section)}의 문제 파일이 없음")
    return json.loads(file.read_text(encoding="utf-8"))


def progress_file(section: str) -> Path:
    return PROGRESS_DIR / f"section{section}.json"


def load_progress(value: str) -> dict:
    """저장된 진행 상황을 돌려줍니다. 문제 파일의 version이 저장 당시와 다르면 stale: true."""
    section = normalize_section(value)
    quiz = load_quiz(section)
    total = len(quiz["questions"])
    file = progress_file(section)
    if not file.exists():
        return {"exists": False, "section": section, "total": total}
    saved = json.loads(file.read_text(encoding="utf-8"))
    results = saved.get("results", [])
    return {
        "exists": True,
        "section": section,
        "total": total,
        "stale": saved.get("version") != quiz.get("version"),
        "next": saved.get("next"),
        "attempt": saved.get("attempt"),
        "results": results,
        "correct": sum(1 for r in results if r in ("O", "R")),
        "wrong": results.count("X"),
        "passed": results.count("P"),
        "updated": saved.get("updated"),
    }


def save_progress(value: str, next_index: int, attempt: int, results: list[str]) -> dict:
    """진행 상황을 검사한 뒤 저장합니다. 잘못된 값이면 오류를 발생시킵니다."""
    section = normalize_section(value)
    quiz = load_quiz(section)
    total = len(quiz["questions"])
    if not 0 <= next_index < total:
        raise ValueError(f"next는 0~{total - 1} 사이여야 함: {next_index}")
    if attempt not in (0, 1):
        raise ValueError(f"attempt는 0 또는 1이어야 함: {attempt}")
    if len(results) != next_index:
        raise ValueError(f"results 개수({len(results)})가 next({next_index})와 같아야 함")
    bad = [r for r in results if r not in RESULT_CODES]
    if bad:
        raise ValueError(f"results 기호는 O, R, X, P만 쓸 수 있음: {', '.join(bad)}")

    PROGRESS_DIR.mkdir(parents=True, exist_ok=True)
    data = {
        "section": section,
        "version": quiz.get("version"),
        "next": next_index,
        "attempt": attempt,
        "results": results,
        "updated": datetime.now(timezone.utc).isoformat(),
    }
    progress_file(section).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def clear_progress(value: str) -> dict:
    section = normalize_section(value)
    progress_file(section).unlink(missing_ok=True)
    return {"cleared": True, "section": section}


def get_option(args: list[str], name: str, default: str | None = None) -> str | None:
    flag = f"--{name}"
    if flag in args and args.index(flag) + 1 < len(args):
        return args[args.index(flag) + 1]
    return default


def main(argv: list[str]) -> None:
    usage = "사용법: python .claude/skills/quiz/scripts/quiz_progress.py show|save|clear <섹션> [--next N --attempt 0|1 --results O,R,X,P]"
    try:
        if len(argv) < 2:
            raise ValueError(usage)
        command, section, rest = argv[0], argv[1], argv[2:]
        if command == "show":
            out = load_progress(section)
        elif command == "save":
            raw = get_option(rest, "results", "") or ""
            results = [r.strip().upper() for r in raw.split(",")] if raw else []
            out = save_progress(section, int(get_option(rest, "next", "-1")), int(get_option(rest, "attempt", "0")), results)
        elif command == "clear":
            out = clear_progress(section)
        else:
            raise ValueError(usage)
        print(json.dumps(out, ensure_ascii=False))
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
