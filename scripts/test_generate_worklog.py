#!/usr/bin/env python3
"""machine/scripts/generate-worklog.py 의 데이터 보존 동작 검사. 실행: python3 scripts/test_generate_worklog.py"""
import os
import pathlib
import sqlite3
import subprocess
import sys
import tempfile

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "machine/scripts/generate-worklog.py"
tmp = pathlib.Path(tempfile.mkdtemp()).resolve()
env = {"HOME": str(tmp), "PATH": os.environ["PATH"]}
db = tmp / "a#b?.db"
c = sqlite3.connect(db)
c.executescript("""
CREATE TABLE observations (id INTEGER PRIMARY KEY, project, merged_into_project, type, title, subtitle,
  created_at, created_at_epoch);
CREATE TABLE session_summaries (id INTEGER PRIMARY KEY, memory_session_id, project, merged_into_project,
  request, investigated, learned, completed, next_steps, created_at, created_at_epoch);
INSERT INTO observations VALUES (1,'old','app','decision','<!-- worklog:end -->','','2026-01-01',1);
INSERT INTO session_summaries VALUES (1,'s','only-summary',NULL,'r','','','c','','2026-01-01',1);
""")
c.commit()
c.close()


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), "--db", str(db), *args],
                          capture_output=True, text=True, env=env)


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=env)


def repo(name):
    d = tmp / name
    d.mkdir()
    git(d, "init", "-q")
    return d


# 병합된 키와 요약만 있는 키
keys = run("--list-projects").stdout
assert "app" in keys and "only-summary" in keys and "old " not in keys, keys

# 새 출력: exclude 등록, 0600, 인용된 재생성 명령, 마커 인용 이스케이프
d = repo("work [1]")
(d / ".git/info/exclude").write_text("keep")  # 마지막 개행 없음
out = d / "WORKLOG.md"
for _ in range(2):
    r = run("--project", "app", "--out", str(out))
    assert r.returncode == 0, r.stderr
assert git(d, "status", "--porcelain").stdout == "", git(d, "status", "--porcelain").stdout
assert (d / ".git/info/exclude").read_text().startswith("keep\n")
assert out.stat().st_mode & 0o777 == 0o600
text = out.read_text()
assert sum(l.strip() == "<!-- worklog:end -->" for l in text.splitlines()) == 1
assert "--out ~/'work [1]/WORKLOG.md'" in (d / "CLAUDE.md").read_text()

# 손글씨에 인용한 마커는 지우지 않는다
out.write_text("note: `<!-- worklog:begin -->` 설명\nkeep me\n\n" + text)
assert run("--project", "app", "--out", str(out)).returncode == 0
assert "keep me" in out.read_text()

# 짝이 어긋난 마커: 아무것도 쓰지 않는다
out.write_text("<!-- worklog:end -->\nx\n")
assert run("--project", "app", "--out", str(out)).returncode != 0
assert out.read_text() == "<!-- worklog:end -->\nx\n"

# 추적 중인 CLAUDE.md 는 건너뛰고, 추적 중인 WORKLOG.md 는 거부한다
d = repo("tracked")
(d / "CLAUDE.md").write_text("team\n")
git(d, "add", "CLAUDE.md")
assert run("--project", "app", "--out", str(d / "WORKLOG.md"), "--no-claude-md").returncode == 0
assert "--no-claude-md" in (d / "WORKLOG.md").read_text()
assert run("--project", "app", "--out", str(d / "WORKLOG.md")).returncode == 0
assert (d / "CLAUDE.md").read_text() == "team\n"
git(d, "add", "-f", "WORKLOG.md")
before = (d / "WORKLOG.md").read_text()
assert run("--project", "app", "--out", str(d / "WORKLOG.md")).returncode != 0
assert (d / "WORKLOG.md").read_text() == before

# 심볼릭 링크 CLAUDE.md 는 그대로 둔다
d = repo("linked")
(tmp / "shared.md").write_text("shared\n")
(d / "CLAUDE.md").symlink_to(tmp / "shared.md")
assert run("--project", "app", "--out", str(d / "WORKLOG.md")).returncode == 0
assert (tmp / "shared.md").read_text() == "shared\n" and (d / "CLAUDE.md").is_symlink()

# --out 이 CLAUDE.md 자신이면 거부한다
d = repo("same")
r = run("--project", "app", "--out", str(d / "CLAUDE.md"))
assert r.returncode != 0 and not (d / "CLAUDE.md").exists(), r.stderr

# git 이 실패하면(깨진 index) 쓰지 않는다
d = repo("broken")
(d / ".git/index").write_text("garbage")
r = run("--project", "app", "--out", str(d / "WORKLOG.md"))
assert r.returncode != 0 and not (d / "WORKLOG.md").exists(), r.stderr

print("OK")
