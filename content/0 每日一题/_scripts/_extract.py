# -*- coding: utf-8 -*-
import fitz, sys
doc = fitz.open(r"C:\Users\User\Documents\数学知识库\0 每日一题\cmc2025A.pdf")
out = []
for i, page in enumerate(doc):
    out.append("=== PAGE %d ===" % (i+1))
    out.append(page.get_text())
txt = "\n".join(out)
with open(r"C:\Users\User\Documents\数学知识库\0 每日一题\_cmc2025A.txt", "w", encoding="utf-8") as f:
    f.write(txt)
print("pages:", len(doc))
print(txt[:6000])
