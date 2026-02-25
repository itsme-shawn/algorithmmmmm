#!/usr/bin/env python3
"""
README_sync.md 및 ALL_PROBLEMS.md 생성 스크립트.

역할:
  1. README_sync.md — README.md 와 레포 md 비교 (기존)
  2. ALL_PROBLEMS.md — 소스 파일이 있는 모든 문제를 카테고리별로 정리 (신규)
     - {num}.md / {num}_REVIEW.md 의 YAML front-matter 만 사용
     - front-matter 없는 문제는 "미분류 / ??" 로 표시

사용법:
    python generate_readme_sync.py
"""

import re
from collections import defaultdict
from pathlib import Path


# ─────────────────────────────────────────────────────────────────────────────
# Front-matter 파싱 (외부 의존성 없음)
# ─────────────────────────────────────────────────────────────────────────────

def parse_frontmatter(md_path: Path) -> dict:
    """파일 상단의 YAML front-matter 를 파싱한다 (단순 key: value 형식)."""
    try:
        content = md_path.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            return {}
        end = content.find("\n---\n", 4)
        if end == -1:
            return {}
        fm: dict = {}
        for line in content[4:end].splitlines():
            if ": " in line:
                k, _, v = line.partition(": ")
                fm[k.strip()] = v.strip()
        return fm
    except Exception:
        return {}


def clean_h1_title(raw: str) -> str:
    """H1 제목에서 순수 문제명만 추출한다.

    예) 'BOJ 1316 — 그룹 단어 체커 (w/ chatgpt)' → '그룹 단어 체커'
        'Programmers 43165 — 타겟 넘버'           → '타겟 넘버'
    """
    t = re.sub(r'^(?:BOJ|Programmers)\s+\d+\s*[—\-–]\s*', '', raw)
    t = re.sub(r'\s*\(w/[^)]+\)\s*$', '', t)
    return t.strip()


def parse_title_from_md(md_path: Path) -> str:
    """md 파일의 첫 번째 H1 제목을 추출·정제한다."""
    try:
        for line in md_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return clean_h1_title(line[2:].strip())
    except Exception:
        pass
    return ""


# ─────────────────────────────────────────────────────────────────────────────
# 전체 문제 데이터 수집
# ─────────────────────────────────────────────────────────────────────────────

def collect_readme_categories(readme_path: Path) -> list[str]:
    """README.md 의 ### 섹션명 목록을 순서대로 반환한다 (카테고리 정렬용)."""
    text = readme_path.read_text(encoding="utf-8")
    return re.findall(r"^### (.+)$", text, re.MULTILINE)


SOURCE_EXTS = {".py", ".java", ".cpp", ".c", ".js", ".ts", ".go", ".kt", ".rs"}


def _find_problem_dirs(base: Path) -> dict[str, dict]:
    """숫자 이름의 폴더 중 소스 파일이 있는 것을 수집한다.

    반환값: {pid: {"dir": Path, "md": Path | None}}
    """
    found: dict[str, dict] = {}
    for d in sorted(base.iterdir()):           # range 폴더 (1000~9999, 10000~ …)
        if not d.is_dir():
            continue
        for prob_dir in sorted(d.iterdir()):   # 문제번호 폴더
            if not prob_dir.is_dir() or not prob_dir.name.isdigit():
                continue
            has_source = any(f.suffix in SOURCE_EXTS for f in prob_dir.iterdir() if f.is_file())
            if not has_source:
                continue
            pid = prob_dir.name
            # {num}_REVIEW.md 우선, 없으면 {num}.md
            md_path = prob_dir / f"{pid}_REVIEW.md"
            if not md_path.exists():
                md_path = prob_dir / f"{pid}.md"
                if not md_path.exists():
                    md_path = None
            found[pid] = {"dir": prob_dir, "md": md_path}
    return found


def collect_all_problem_data() -> list[dict]:
    """소스 파일이 있는 모든 문제를 수집한다. 데이터 소스는 front-matter 만 사용."""
    problems: list[dict] = []
    platform_roots = [("BOJ", Path("BOJ")), ("Programmers", Path("programmers"))]

    for platform, base in platform_roots:
        if not base.exists():
            continue
        for pid, info in sorted(_find_problem_dirs(base).items(), key=lambda x: int(x[0])):
            md_path = info["md"]
            fm = parse_frontmatter(md_path) if md_path else {}

            title = fm.get("title") or (parse_title_from_md(md_path) if md_path else "")
            link  = md_path.as_posix() if md_path else info["dir"].as_posix()

            problems.append({
                "id":       pid,
                "platform": platform,
                "tier":     fm.get("tier",     "??"),
                "title":    title,
                "category": fm.get("category", ""),
                "key_idea": fm.get("key_idea", ""),
                "link":     link,
            })
    return problems


# ─────────────────────────────────────────────────────────────────────────────
# ALL_PROBLEMS.md 기존 값 로드 (병합용)
# ─────────────────────────────────────────────────────────────────────────────

def load_existing_all_problems(path: Path) -> dict[str, dict]:
    """기존 ALL_PROBLEMS.md에서 채워진 메타데이터를 읽어온다.

    반환값: {pid: {"tier": ..., "title": ..., "category": ..., "key_idea": ...}}
    front-matter가 없는 문제에 대한 fallback 용도로 사용.
    """
    if not path.exists():
        return {}
    existing: dict[str, dict] = {}
    title_re = re.compile(r'^\[([^\]]+)\]')
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        parts = [p.strip() for p in line.split("|")]
        # | platform | tier | pid | title_link | category | key_idea |
        # → split 결과: ['', platform, tier, pid, title_link, category, key_idea, '']
        if len(parts) < 8:
            continue
        platform = parts[1]
        if platform not in ("BOJ", "Programmers"):
            continue
        pid = parts[3]
        if not pid.isdigit():
            continue
        tier      = parts[2]
        link_cell = parts[4]
        category  = parts[5]
        key_idea  = parts[6]
        entry: dict = {}
        if tier and tier != "??":
            entry["tier"] = tier
        # 링크셀에서 제목 추출 — 숫자만인 경우(채워지지 않은 것)는 저장하지 않음
        m = title_re.match(link_cell)
        if m and not m.group(1).isdigit():
            entry["title"] = m.group(1)
        if category:
            entry["category"] = category
        if key_idea:
            entry["key_idea"] = key_idea
        if entry:
            existing[pid] = entry
    return existing


def merge_existing_meta(problems: list[dict], existing: dict[str, dict]) -> None:
    """front-matter가 없는 필드에 한해 기존 ALL_PROBLEMS.md 값을 채운다 (in-place)."""
    for p in problems:
        ex = existing.get(p["id"], {})
        if p["tier"] == "??" and "tier" in ex:
            p["tier"] = ex["tier"]
        if not p["title"] and "title" in ex:
            p["title"] = ex["title"]
        if not p["category"] and "category" in ex:
            p["category"] = ex["category"]
        if not p["key_idea"] and "key_idea" in ex:
            p["key_idea"] = ex["key_idea"]


# ─────────────────────────────────────────────────────────────────────────────
# ALL_PROBLEMS.md 생성
# ─────────────────────────────────────────────────────────────────────────────

_TABLE_HEADER = [
    "| 플랫폼 | 티어 | 문제번호 | 문제명(링크) | 카테고리 | 주요 도구/아이디어 |",
    "| --- | --- | --- | --- | --- | --- |",
]


def _make_rows(problems: list[dict]) -> list[str]:
    rows = []
    for p in sorted(problems, key=lambda p: int(p["id"])):
        title_cell = f"[{p['title']}]({p['link']})" if p["title"] else f"[{p['id']}]({p['link']})"
        rows.append(
            f"| {p['platform']} | {p['tier']} | {p['id']} | {title_cell} | {p['category']} | {p['key_idea']} |"
        )
    return rows


def generate_all_problems_md(problems: list[dict]) -> str:
    boj_problems  = [p for p in problems if p["platform"] == "BOJ"]
    prog_problems = [p for p in problems if p["platform"] != "BOJ"]

    lines = [
        "# 전체 문제 목록",
        "",
        "> `generate_readme_sync.py` 로부터 자동 생성",
        "",
        "## BOJ",
        "",
        *_TABLE_HEADER,
        *_make_rows(boj_problems),
        "",
    ]
    if prog_problems:
        lines += [
            "## Programmers",
            "",
            *_TABLE_HEADER,
            *_make_rows(prog_problems),
            "",
        ]
    return "\n".join(lines)


# ─────────────────────────────────────────────────────────────────────────────
# 기존 기능: README_sync.md
# ─────────────────────────────────────────────────────────────────────────────

def collect_readme_entries(readme_path: Path) -> dict:
    text = readme_path.read_text(encoding="utf-8")
    # 새 형식: | 플랫폼 | 티어 | 문제번호 | [문제명](링크) | ...
    pattern = re.compile(r"\|\s*\w[\w/]*\s*\|\s*\S+\s*\|\s*(\d+)\s*\|\s*\[([^\]]+)\]\(([^)]+)\)")
    return {m.group(1): {"path": m.group(3)} for m in pattern.finditer(text)}


def collect_repo_md() -> dict:
    """{num}.md 및 {num}_REVIEW.md 를 모두 인식한다."""
    repo: dict = {}
    pattern = re.compile(r"^(\d+)(?:_REVIEW)?$")
    for path in Path("BOJ").rglob("*.md"):
        m = pattern.match(path.stem)
        if m:
            pid = m.group(1)
            if pid not in repo or "_REVIEW" in path.stem:
                repo[pid] = path.as_posix()
    return repo


def build_table(repo: dict, readme: dict,
                missing: list | None = None, extra: list | None = None) -> str:
    missing_set = set(missing or [])
    extra_set   = set(extra or [])

    def sort_key(pid: str):
        if pid in missing_set: return (0, int(pid))
        if pid in extra_set:   return (1, int(pid))
        return (2, int(pid))

    ids = sorted(set(repo) | set(readme), key=sort_key)
    lines = [
        "| 문제번호 | 레포 md 경로 | README 포함? | README 링크 |",
        "| --- | --- | --- | --- |",
    ]
    for pid in ids:
        rp  = repo.get(pid, "")
        rdp = readme.get(pid, {}).get("path", "")
        repo_link = f"[{Path(rp).name}]({rp})" if rp else "-"
        rd_link   = f"[링크]({rdp})"            if rdp else "-"
        in_readme = "Y" if pid in readme else "N"
        lines.append(f"| {pid} | {repo_link} | {in_readme} | {rd_link} |")
    return "\n".join(lines)


# ─────────────────────────────────────────────────────────────────────────────
# main
# ─────────────────────────────────────────────────────────────────────────────

def main() -> None:
    readme_path = Path("README.md")

    # ── 1. README_sync.md ────────────────────────────────────────────────────
    repo   = collect_repo_md()
    readme = collect_readme_entries(readme_path)

    missing = sorted(set(repo) - set(readme), key=int)
    extra   = sorted(set(readme) - set(repo), key=int)

    header = [
        "# README Sync Check",
        "",
        "README의 문제 분류 표와 레포 내 복기용 md 목록을 비교한 결과입니다.",
        "",
        "(generate_readme_sync.py 로부터 생성)",
        "",
        "## README에 누락된 복기 md (레포에는 md 존재)",
    ]
    header += [f"- {p} — 경로: `{repo[p]}`" for p in missing] or ["- 없음"]
    header += ["", "## README에는 있지만 복기 md가 없는 것"]
    header += [f"- {p} — README 링크: `{readme[p]['path']}`" for p in extra] or ["- 없음"]

    table = build_table(repo, readme, missing=missing, extra=extra)
    Path("README_sync.md").write_text(
        "\n".join(header + ["", "## 전체 내역", "", table]),
        encoding="utf-8",
    )
    print("Generated README_sync.md")

    # ── 2. ALL_PROBLEMS.md ───────────────────────────────────────────────────
    all_problems_path = Path("ALL_PROBLEMS.md")
    existing_meta = load_existing_all_problems(all_problems_path)   # 기존 값 보존
    all_problems  = collect_all_problem_data()
    merge_existing_meta(all_problems, existing_meta)                 # front-matter 없는 필드 채우기
    all_problems_path.write_text(
        generate_all_problems_md(all_problems),
        encoding="utf-8",
    )
    print("Generated ALL_PROBLEMS.md")


if __name__ == "__main__":
    main()
