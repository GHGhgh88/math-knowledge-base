# -*- coding: utf-8 -*-
import fitz
doc = fitz.open(r"C:\Users\User\Documents\数学知识库\0 每日一题\cmc2025A.pdf")
base = r"C:\Users\User\Documents\数学知识库\0 每日一题\_pg"
for i in range(len(doc)):
    page = doc[i]
    pix = page.get_pixmap(matrix=fitz.Matrix(2.2, 2.2))
    pix.save("%s%d.png" % (base, i+1))
print("done", len(doc))
