#!/usr/bin/env python3
"""將 names.xml 的 <CN> 欄位改寫成 <EN> 的英文人名。

遊戲內建的 <CN> 人名是機翻結果，不堪使用（例：A.C. -> 交流電、Aad -> 廣告），
所以人名字庫的做法是讓中文欄位直接顯示英文原名。

用法:
    python3 tools/localize_names.py                          # temp/names.xml -> data/database/names.xml
    python3 tools/localize_names.py IN.xml OUT.xml
    python3 tools/localize_names.py --verify [OUT.xml [IN.xml]]  # 只檢查，不寫檔；給 IN 才會比對其他欄位

原始檔有少數記錄沒有 <CN>，會補上標籤（放在 <NL> 之前，沒有 <NL> 就放在 </N> 之前）。

刻意採用逐行字串取代而非 XML 重新序列化：原檔的排版與實體跳脫必須原封不動，
重新序列化除了製造無謂的差異，也有掉資料的風險。
"""

import os
import re
import sys

EN_RE = re.compile(r"<EN>(.*?)</EN>")
CN_RE = re.compile(r"<CN>(.*?)</CN>")
# 沒有 <CN> 的記錄要補在哪裡：語言欄位之後、<NL> 或 </N> 之前
INSERT_RE = re.compile(r"(?=<NL>|</N>)")
RECORD_RE = re.compile(r'<N nid="\d+"[^>]*>.*?</N>')

DEFAULT_SRC = "temp/names.xml"
DEFAULT_DST = "data/database/names.xml"


def convert(src, dst):
    lines = 0
    rewritten = 0
    already = 0
    added = 0
    anomalies = []

    tmp = dst + ".tmp"
    with open(src, encoding="utf-8", newline="") as fin, \
         open(tmp, "w", encoding="utf-8", newline="") as fout:
        for lineno, line in enumerate(fin, 1):
            lines += 1
            if not RECORD_RE.match(line):
                fout.write(line)
                continue

            en = EN_RE.search(line)
            if en is None:
                # 沒有 EN 就沒有可靠的來源可用，原樣保留
                anomalies.append(lineno)
                fout.write(line)
                continue

            new_cn = "<CN>" + en.group(1) + "</CN>"
            if CN_RE.search(line) is None:
                fout.write(INSERT_RE.sub(lambda _m: new_cn, line, count=1))
                added += 1
                continue

            new_line = CN_RE.sub(lambda _m: new_cn, line, count=1)
            if new_line == line:
                already += 1
            else:
                rewritten += 1
            fout.write(new_line)

    os.replace(tmp, dst)

    print(f"讀取 {src} -> 寫入 {dst}")
    print(f"  總行數      : {lines}")
    print(f"  改寫記錄    : {rewritten}")
    print(f"  原本已相同  : {already}")
    print(f"  補上 CN     : {added}")
    print(f"  異常(無 EN) : {len(anomalies)}"
          + (f" 行號 {anomalies[:10]}" if anomalies else ""))


def verify(path, src=None):
    """檢查輸出檔：每筆都有 CN 且全等於 EN；有給原檔時，另檢查 CN 以外未被更動。"""
    with open(path, encoding="utf-8", newline="") as f:
        out = f.read()

    records = RECORD_RE.findall(out)
    mismatched = 0
    missing = 0
    for rec in records:
        en = EN_RE.search(rec)
        cn = CN_RE.search(rec)
        if cn is None:
            missing += 1
        elif en is None or en.group(1) != cn.group(1):
            mismatched += 1

    print(f"檢查 {path}")
    print(f"  記錄數        : {len(records)}")
    print(f"  CN != EN      : {mismatched}")
    print(f"  沒有 CN 標籤  : {missing}")

    ok = bool(records) and mismatched == 0 and missing == 0

    if src:
        with open(src, encoding="utf-8", newline="") as f:
            original = f.read()
        same = CN_RE.sub("", original) == CN_RE.sub("", out)
        print(f"  CN 以外的內容 : {'與原檔一致' if same else '與原檔不符'}")
        ok = ok and same

    print("  結果          : " + ("PASS" if ok else "FAIL"))
    return ok


def main(argv):
    if "--verify" in argv:
        argv = [a for a in argv if a != "--verify"]
        target = argv[0] if argv else DEFAULT_DST
        source = argv[1] if len(argv) > 1 else None
        return 0 if verify(target, source) else 1

    src = argv[0] if argv else DEFAULT_SRC
    dst = argv[1] if len(argv) > 1 else DEFAULT_DST
    convert(src, dst)
    return 0 if verify(dst, src) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
