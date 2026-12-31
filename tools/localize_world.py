#!/usr/bin/env python3
"""依 tools/world_names.tsv 把 world_default.xml 的地名換成繁體中文。

選中文時遊戲讀的是 name / short / dem，不會讀 *_korean，所以直接覆蓋這三個欄位；
代價是切到其他語言時也會顯示中文。

執行檔會用英文名稱查找部分國家與球隊城市（檔頭註解也有警告），這些 name 刻意保留英文，
國家改把中文放在 short。洲名、族裔、AUTO-REGION 等寫死在執行檔的名稱也不動。

用法:
    python3 tools/localize_world.py               # temp/world_default.xml -> data/database/world_default.xml
    python3 tools/localize_world.py IN.xml OUT.xml
"""

import csv
import html
import os
import re
import sys

TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "world_names.tsv")
DEFAULT_SRC = "temp/world_default.xml"
DEFAULT_DST = "data/database/world_default.xml"

TAG_RE = re.compile(r'<(NATION|STATE|CITY|REGION) id="(\d+)"[^>]*>')


def load_table():
    table = {}
    with open(TABLE, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            table.setdefault((r["類型"], r["id"]), []).append(
                (r["欄位"], r["英文原文"], r["中文"]))
    return table


def main(argv):
    src = argv[0] if argv else DEFAULT_SRC
    dst = argv[1] if len(argv) > 1 else DEFAULT_DST
    table = load_table()
    with open(src, encoding="utf-8", newline="") as f:
        original = f.read()

    seen = set()
    problems = []
    count = 0

    def translate(m):
        nonlocal count
        key = (m.group(1), m.group(2))
        tag = m.group(0)
        if key not in table:
            return tag
        seen.add(key)
        for attr, english, chinese in table[key]:
            value = html.escape(chinese)
            found = re.search(rf' {attr}="([^"]*)"', tag)
            current = html.unescape(found.group(1)) if found else ""
            if current != english:
                # 改版後同一個 id 換了地方：不亂套譯名，列出來人工處理
                problems.append(f"{key} {attr}: {current!r} != {english!r}")
            elif found:
                tag = tag[:found.start(1)] + value + tag[found.end(1):]
                count += 1
            else:
                # 多數國家沒有 short，補在 name 後面
                end = re.search(r' name="[^"]*"', tag).end()
                tag = tag[:end] + f' {attr}="{value}"' + tag[end:]
                count += 1
        return tag

    out = TAG_RE.sub(translate, original)
    problems += [f"{key} 在原始檔找不到" for key in table if key not in seen]
    print(f"改寫 {count} 個欄位（{len(seen)} 筆地名）")
    if problems:
        print("對照表與原始檔不符，未寫檔：", *problems, sep="\n  ")
        return 1

    with open(dst + ".tmp", "w", encoding="utf-8", newline="") as f:
        f.write(out)
    os.replace(dst + ".tmp", dst)
    print(f"寫入 {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
