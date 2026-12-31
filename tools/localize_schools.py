#!/usr/bin/env python3
"""把 schools.xml 台灣、日本、韓國學校的 <NAME> 換成繁體中文校名。

譯名在 tools/school_names.tsv（id、國家、英文原名、中文、備註）。

遊戲只認得 <NAME> 和 <NAME_KOREAN>；實測過新增 <NAME_CHINESE> 沒有效果，
所以直接覆蓋 <NAME>。代價是切到英文等其他語言時，這些學校也會顯示中文。
其他欄位與其他國家的學校一律不動。

用法:
    python3 tools/localize_schools.py               # temp/schools.xml -> data/database/schools.xml
    python3 tools/localize_schools.py IN.xml OUT.xml
"""

import csv
import html
import os
import re
import sys

DEFAULT_SRC = "temp/schools.xml"
DEFAULT_DST = "data/database/schools.xml"

TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "school_names.tsv")
NIDS = {"43", "98", "177"}  # 台灣、日本、韓國

SCHOOL_RE = re.compile(r"<SCHOOL [^>]*>.*?</SCHOOL>", re.S)
NAME_RE = re.compile(r"<NAME>.*?</NAME>")


def load_names():
    with open(TABLE, encoding="utf-8", newline="") as f:
        return {r["id"]: (r["英文原名"], r["中文"])
                for r in csv.DictReader(f, delimiter="\t")}


def main(argv):
    src = argv[0] if argv else DEFAULT_SRC
    dst = argv[1] if len(argv) > 1 else DEFAULT_DST
    with open(src, encoding="utf-8", newline="") as f:
        original = f.read()

    names = load_names()
    done = []
    problems = []

    def translate(m):
        record = m.group(0)
        head = record[:record.index(">")]
        if re.search(r'\bnid="(\d+)"', head).group(1) not in NIDS:
            return record
        sid = re.search(r'\bid="(\d+)"', head).group(1)
        done.append(sid)
        english = html.unescape(NAME_RE.search(record).group(0)[6:-7]).strip()
        if sid not in names or names[sid][0] != english:
            # 改版新增的學校，或同一個 id 換了學校：不亂套譯名，列出來人工處理
            problems.append(f"{sid} {english}")
            return record
        return NAME_RE.sub(
            lambda _m: f"<NAME>{html.escape(names[sid][1], quote=False)}</NAME>",
            record, count=1)

    out = SCHOOL_RE.sub(translate, original)

    a, b = original.split("\n"), out.split("\n")
    changed = [y for x, y in zip(a, b) if x != y]
    ok = (len(a) == len(b) and set(done) == set(names) and not problems
          and all(NAME_RE.fullmatch(y.strip()) for y in changed))
    print(f"台日韓學校 {len(done)} 所，改寫 {len(changed)} 行；"
          f"只動到 <NAME> 且無遺漏：{ok}")
    if problems:
        print("對照表缺漏或英文名不符：", *problems, sep="\n  ")
    if not ok:
        return 1

    with open(dst + ".tmp", "w", encoding="utf-8", newline="") as f:
        f.write(out)
    os.replace(dst + ".tmp", dst)
    print(f"寫入 {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
