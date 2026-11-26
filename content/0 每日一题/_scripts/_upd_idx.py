# -*- coding: utf-8 -*-
import io

path = r"C:\Users\User\Documents\数学知识库\0 每日一题\每日一题 索引.md"
with io.open(path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")

# 1) update 高等代数 count 32 -> 33
for i, ln in enumerate(lines):
    if ln.startswith("| 高等代数 |"):
        lines[i] = ln.replace("| 32 |", "| 33 |")
        break

new_entry = "- [[2026-10-13 高代-正交矩阵相似性与特征值|2026-10-13 (CMC 2020 预赛 数A 第3题)]]：$A,B$ 为 $2020$ 阶正交阵，$Ax=Bx$ 解空间维数 $3$，化为单正交阵 $C=A^{-1}B$ 后其特征值 $1$ 的（几何=代数）重数为奇数，虚特征值共轭配对推 $-1$ 也奇数重，故 $|A^{-1}B|=-1$，即 $|A|=-|B|$，证 $A,B$ 不相似"

# insert before the CMC 2020 数A 第4题 line (same year/type, 第3题在前)
idx = None
for i, ln in enumerate(lines):
    if "CMC 2020 预赛 数A 第4题" in ln:
        idx = i
        break
assert idx is not None, "anchor not found"
lines.insert(idx, new_entry)

with io.open(path, "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(lines))
print("OK inserted at", idx)
