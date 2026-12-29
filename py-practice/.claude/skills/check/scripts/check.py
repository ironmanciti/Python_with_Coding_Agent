# 빈칸 채우기 실습 채점 스크립트
# 사용법: python .claude/skills/check/scripts/check.py <키 | 파일 경로 | list>
#   키: "2-1" = exercises/section02 의 01_*.py, "9-1" = exercises/section09 의 test_01_*.py
# 실습 파일을 실행하여 파일 끝의 "기대 출력" 블록과 실제 출력을 비교하고, 결과를 JSON으로 출력한다.
# 파일 이름이 test_ 로 시작하는 실습은 pytest 로 실행하고, pytest 결과의 요약 줄을 비교한다.
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path.cwd()
EX_DIR = ROOT / "exercises"
FILE_PATTERN = re.compile(r"^(?:test_)?(\d+)_.*\.py$")
LABEL_PATTERN = re.compile(r"빈칸\s*(\d+)")
TIMEOUT = 10

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def fail(message: str) -> None:
    print(json.dumps({"ok": False, "error": message}, ensure_ascii=False, indent=2))
    sys.exit(2)


def rel(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def list_exercises() -> list[dict]:
    items = []
    if not EX_DIR.is_dir():
        return items
    for section_dir in sorted(EX_DIR.iterdir()):
        m = re.match(r"^section(\d+)$", section_dir.name)
        if not m or not section_dir.is_dir():
            continue
        for file in sorted(section_dir.iterdir()):
            f = FILE_PATTERN.match(file.name)
            if not f:
                continue
            first = file.read_text(encoding="utf-8").splitlines()[0].lstrip("#").strip()
            items.append({
                "key": f"{int(m.group(1))}-{int(f.group(1))}",
                "file": rel(file),
                "title": first,
                "mtime": file.stat().st_mtime,
            })
    return items


def find_file(arg: str | None) -> str:
    items = list_exercises()
    if not arg:
        # 인자가 없으면 가장 최근에 저장한 실습 파일
        if not items:
            fail("exercises 폴더에 실습 파일이 없습니다.")
        return max(items, key=lambda it: it["mtime"])["file"]
    for it in items:
        if it["key"] == arg:
            return it["file"]
    path = (ROOT / arg)
    if path.is_file():
        return rel(path)
    fail(f"실습 '{arg}' 을(를) 찾을 수 없습니다. 'list' 로 목록을 확인하세요.")
    return ""


def split_code_comment(line: str) -> tuple[str, str]:
    """줄을 코드 부분과 주석 부분으로 나눈다. 문자열 안의 # 은 주석으로 보지 않는다."""
    quote = None
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if line.startswith(quote, i):
                i += len(quote)
                quote = None
                continue
        elif line.startswith('"""', i) or line.startswith("'''", i):
            quote = line[i:i + 3]
            i += 3
            continue
        elif ch in "\"'":
            quote = ch
        elif ch == "#":
            return line[:i], line[i + 1:]
        i += 1
    return line, ""


def parse(file: str) -> dict:
    source = (ROOT / file).read_text(encoding="utf-8")
    lines = source.splitlines()

    # 기대 출력 블록: '""" 기대 출력' 다음 줄부터 '"""' 앞 줄까지
    start = next((i for i, l in enumerate(lines) if re.match(r'^"""\s*기대 출력', l.strip())), -1)
    if start == -1:
        fail(f"{file} 에 '기대 출력' 블록이 없습니다.")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].strip() == '"""'), len(lines))
    expected = []
    for l in lines[start + 1:end]:
        m = re.match(r"^(.*?)\s{2,}<-\s*빈칸\s*([\d, ]+)$", l)
        if m:
            expected.append({"text": m.group(1).rstrip(), "blanks": [int(n) for n in m.group(2).split(",") if n.strip()]})
        else:
            expected.append({"text": l.rstrip(), "blanks": []})

    # 빈칸: 코드 줄 끝의 "# 빈칸 N" 주석. 코드 부분에 ___ 가 남아 있으면 채우지 않은 빈칸이다.
    blanks = []
    for idx, line in enumerate(lines[:start]):
        code, comment = split_code_comment(line)
        if not code.strip():
            continue
        label = LABEL_PATTERN.search(comment)
        if not label:
            continue
        blanks.append({
            "number": int(label.group(1)),
            "line": idx + 1,
            "filled": "___" not in code,
            "code": code.strip(),
        })
    blanks.sort(key=lambda b: b["number"])
    return {"lines": lines[:start], "expected": expected, "blanks": blanks}


def child_env() -> dict:
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["COLUMNS"] = "200"
    return env


def run_script(file: str) -> tuple[list[str], dict | None]:
    path = (ROOT / file).resolve()
    # 실습이 만드는 파일(todos.json 등)이 저장소에 남지 않도록 임시 폴더에서 실행한다.
    with tempfile.TemporaryDirectory() as tmp:
        try:
            run = subprocess.run(
                [sys.executable, str(path)], cwd=tmp, capture_output=True,
                stdin=subprocess.DEVNULL, timeout=TIMEOUT, env=child_env(),
                encoding="utf-8", errors="replace",
            )
        except subprocess.TimeoutExpired:
            return [], {"name": "Timeout", "message": f"{TIMEOUT}초 안에 끝나지 않았습니다. 반복문이 끝나는지 확인하세요.", "line": None}
    stdout = run.stdout.replace("\r\n", "\n").rstrip("\n")
    actual = [] if stdout == "" else [l.rstrip() for l in stdout.split("\n")]
    run_error = None
    if run.returncode != 0:
        err = [l for l in run.stderr.strip().splitlines() if l.strip()]
        head = err[-1] if err else ""
        line_no = None
        for l in err:
            m = re.match(r'\s*File "(.+)", line (\d+)', l)
            if m and Path(m.group(1)).name == path.name:
                line_no = int(m.group(2))
        name, _, message = head.partition(":")
        run_error = {"name": name.strip(), "message": message.strip(), "line": line_no}
    return actual, run_error


def function_ranges(lines: list[str]) -> dict[str, tuple[int, int]]:
    """테스트 파일에서 함수 이름과 (시작 줄, 끝 줄)을 찾는다."""
    defs = [(i + 1, m.group(1)) for i, l in enumerate(lines) if (m := re.match(r"^def\s+(\w+)", l))]
    ranges = {}
    for k, (no, name) in enumerate(defs):
        until = defs[k + 1][0] - 1 if k + 1 < len(defs) else len(lines)
        ranges[name] = (no, until)
    return ranges


def run_pytest(file: str, lines: list[str], blanks: list[dict]) -> tuple[list[str], dict | None, list[dict], set[int]]:
    path = (ROOT / file).resolve()
    try:
        run = subprocess.run(
            [sys.executable, "-m", "pytest", path.name, "--no-header", "-p", "no:cacheprovider", "-rfE", "--color=no"],
            cwd=path.parent, capture_output=True, stdin=subprocess.DEVNULL,
            timeout=TIMEOUT * 3, env=child_env(), encoding="utf-8", errors="replace",
        )
    except subprocess.TimeoutExpired:
        return [], {"name": "Timeout", "message": "테스트가 끝나지 않았습니다.", "line": None}, [], set()
    out = run.stdout.replace("\r\n", "\n").splitlines()
    if "No module named pytest" in run.stderr:
        return [], {"name": "ModuleNotFoundError", "message": "pytest 가 설치되어 있지 않습니다. 가상 환경을 활성화하고 pip install -r requirements.txt 를 실행하세요.", "line": None}, [], set()

    actual = []
    for l in out:
        if re.match(r"^collect(ed|ing)\b", l):
            actual.append(re.sub(r"\s+", " ", l.strip()))
        elif re.match(r"^\S*test_\S*\.py \S+", l):
            name, _, rest = l.partition(" ")
            actual.append(re.sub(r"\s+", " ", f"{Path(name).name} {rest.strip()}"))
    summary = next((l for l in reversed(out) if re.match(r"^=+ .* =+$", l)), None)
    if summary:
        text = summary.strip("= ").strip()
        text = re.sub(r"\s+in [\d.]+s.*$", "", text)
        actual.append(text)

    ranges = function_ranges(lines)
    failures = []
    suspects = set()
    run_error = None
    for l in out:
        m = re.match(r"^(FAILED|ERROR) (\S+?)(?:::(\w+))?(?: - (.*))?$", l)
        if not m:
            continue
        kind, _, test, message = m.groups()
        failures.append({"kind": kind, "test": test, "message": (message or "").strip()})
        if test and test in ranges:
            lo, hi = ranges[test]
            suspects.update(b["number"] for b in blanks if lo <= b["line"] <= hi)
    # 수집 단계 오류 (문법 오류, import 오류): 테스트가 하나도 실행되지 않는다
    if any(f["kind"] == "ERROR" and not f["test"] for f in failures):
        e_lines = [l[1:].strip() for l in out if l.startswith("E ")]
        e_line = next((l for l in reversed(e_lines) if re.match(r"^\w+(Error|Exception)\b", l)), e_lines[-1] if e_lines else "")
        name, _, message = e_line.partition(":")
        at = None
        for l in out:
            mm = re.match(rf"^\S*{re.escape(path.name)}:(\d+)", l.strip())
            if mm:
                at = int(mm.group(1))
        if at is None:
            mm = re.search(r"line (\d+)", "\n".join(out))
            at = int(mm.group(1)) if mm else None
        run_error = {"name": name.strip(), "message": message.strip(), "line": at}
    return actual, run_error, failures, suspects


def analyze(file: str) -> dict:
    parsed = parse(file)
    blanks = parsed["blanks"]
    expected = parsed["expected"]
    unfilled = [b["number"] for b in blanks if not b["filled"]]

    failures: list[dict] = []
    test_suspects: set[int] = set()
    if Path(file).name.startswith("test_"):
        actual, run_error, failures, test_suspects = run_pytest(file, parsed["lines"], blanks)
        normalize = lambda s: re.sub(r"\s+", " ", s.strip())
    else:
        actual, run_error = run_script(file)
        normalize = lambda s: s

    total = max(len(expected), len(actual))
    output_lines = []
    wrong = set(test_suspects)
    mismatch = 0
    for i in range(total):
        exp = expected[i] if i < len(expected) else None
        act = actual[i] if i < len(actual) else None
        match = exp is not None and act is not None and normalize(exp["text"]) == normalize(act)
        if not match:
            mismatch += 1
            if exp:
                wrong.update(exp["blanks"])
        output_lines.append({
            "line": i + 1, "match": match,
            "expected": exp["text"] if exp else None,
            "actual": act,
            "blanks": exp["blanks"] if exp else [],
        })

    passed = not unfilled and run_error is None and mismatch == 0 and not failures
    result = {
        "ok": True,
        "file": file,
        "passed": passed,
        "blanks": blanks,
        "unfilled": unfilled,
        "runError": run_error,
        "matched": total - mismatch,
        "total": total,
        "suspectBlanks": sorted(wrong),
        "outputLines": output_lines,
    }
    if Path(file).name.startswith("test_"):
        result["testFailures"] = failures
    return result


def main() -> None:
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "list":
        items = [{"key": it["key"], "file": it["file"], "title": it["title"]} for it in list_exercises()]
        print(json.dumps({"ok": True, "exercises": items}, ensure_ascii=False, indent=2))
        return
    result = analyze(find_file(arg))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
