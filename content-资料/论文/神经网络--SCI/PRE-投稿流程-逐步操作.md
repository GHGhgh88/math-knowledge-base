# PRE 投稿流程（逐步操作 · SURD 统计推断层）

更新：2026-09-24（浅予）。依据 APS 官方 **Web Submission Guidelines（2025-03）** 与 *Physical Review E* **Information for Authors**。
🚨 **关键事实**：**首次投稿只需一个 PDF**（正文 + 图，同一文件）+ **补充材料单独一个 PDF**；`.tex` 源文件等**录用后**才要。
提交口：<https://authors.aps.org/Submissions/login/new> ｜ 状态页：<https://authors.aps.org/Submissions/status/>

## 0. 投稿前准备（都已就绪）
- 正文 PDF：`Codes\SURD论文工作区\PRE论文\main.pdf`（8 页，2 图 1 表，图已嵌在文内）
- 补充材料 PDF：`...\PRE论文\Supplementary\Supplementary_Materials.pdf`（独立文件）
- Cover Letter：`...\PRE论文\CoverLetter-PRE.md`（或 `_submission\04_cover_letter\CoverLetter.pdf`）
- APS 账号：`journals.aps.org/signup`（已有则直接登录）
- ORCID：`0009-0009-6833-8968`（通讯作者必须）｜邮箱：`2422410426@st.usst.edu.cn`

## 1. 登录
用 **APS journal account** 登录提交口（不是 arXiv、不是学校统一认证）。

## 2. Create a New Submission（初始页）
- Journal = **Physical Review E**
- Article type = **Regular Article**（无长度限制）
- Section/Subsection：无强制项可跳过
- arXiv 号：挂了就填（可选）；没挂跳过
- Collaboration：否
- 在此把 **ORCID** 加入 profile（通讯作者必填）
- ⚠️ **此页确认后不可改**；要换刊物只能重开 submission

## 3. Manage Files（上传）
- 上传**正文 PDF**（`main.pdf` → 改名 `SURD-PRE-manuscript.pdf`）
- 用 **Upload supplemental files** 单独上传**补充材料 PDF**
- 源文件（.tex/图）录用后再传即可

## 4. Author & Affiliation
- 作者：Yixuan Tong（Family = Tong，Given = Yixuan）
- 单位（**只到学校级**，勿写学院/系）：University of Shanghai for Science and Technology
- 通讯作者：选本人 ｜ 邮箱 `2422410426@st.usst.edu.cn`

## 5. Open Science 信息页
阅读并确认（预印本 / AI / 开放获取 / 许可）。PRE 默认非 OA——**不选 OA**即不产生费用。

## 6. Data Availability Statement（系统里要填一段文字）
粘贴：
> The reproducibility scripts and the derived data supporting the results are provided as Supplemental Material (ReproducibilityScripts.zip), which contains the inference layer, the estimator and guideline drivers, and the derived JSON files. The E03 energy-cascade and E10 inner/outer-layer turbulence datasets analysed in this work are the publicly available datasets distributed with the official SURD reference implementation [Martínez-Sánchez et al., Nat. Commun. 15, 9296 (2024)]; both the reference code and those datasets are covered by that repository's own licence.

## 7. Title / Abstract / Other Info
- **Title**：A Calibrated Statistical Inference Layer for the Synergistic–Unique–Redundant Decomposition of Multivariate Time Series
- **Abstract**（纯文本，312 词，上限 <500 词 ✓）：
> Directed influence between the variables of a multivariate time series is a central problem in the physics of complex systems, with turbulent flows, climate, neural activity, and financial markets as common examples; most available tools, however, answer only whether one variable influences another. The synergistic-unique-redundant decomposition (SURD) separates this influence into redundant, unique, and synergistic components, and also quantifies the information leak left by unobserved variables. It is non-intrusive, works with scarce samples, and is increasingly used for data-driven discovery. Its components, however, are point estimates from a plug-in histogram: their uncertainty is not controlled, so on data without coupling the method returns nonzero values that are easily mistaken for causal structure, and the reported values depend on the sample size and on the binning. We address this by adding an inference layer to the decomposition. The layer consists of a surrogate null-model ensemble with empirical p-values, a numerical resolution floor, and Benjamini-Hochberg q-values. We calibrate the per-component false-positive rate for independent and autocorrelated null data, measure the detection power as a function of coupling strength, and, using more than 2000 runs up to N=10^4, compare the bias and variance of five mutual-information estimators (one used only as a surrogate) and derive a bin-count rule and the sample size needed for a target resolution. On synthetic null data the unregulated estimator returns spurious components at rates up to 88%, whereas with the calibrated layer the per-component false-positive rate stays at the nominal level, and below it once the numerical floor is applied, while the power on the strong couplings tested remains close to one; the layer also recovers the multiscale causal structure of the official energy-cascade benchmark. The result is a decomposition whose components can be tested with a controlled false-positive rate, and because the same estimator-and-binning dependence appears in other information decompositions, the procedure carries over to them as well.
- 中文名作者：如需并列显示中文名可勾选（可选）

## 8. PhySH（主题分类）
先选 **Theoretical**，再 Add terms（搜索→勾选→右侧 Selected），**星标一个 primary**。建议 5 个（拼写已用 APS 论文核实）：
1. **Information theory** ← 设为 primary
2. Time series analysis
3. Complex systems
4. Statistical methods
5. Machine learning
（可选第 6：`Stochastic processes & statistics` 或 `Fluid dynamics`）

## 9. Editorial Info
- 可填"为何适合本刊/本栏"（= Cover Letter 浓缩）；并把 **Cover Letter 全文**粘贴到 cover letter 字段
- 推荐/回避审稿人：本稿 = **无**（留空或填 None）
- 非 joint submission，无需注明

## 10. Final Review → Submit Manuscript
逐页 Revisit 核对（文件 / 作者 / 单位 / DAS / PhySH / 摘要）→ 点 **Submit Manuscript** → 网页+邮件确认 → 记下**临时 ID**（形如 `es2026sep24_xxx`）。

## 11. 投稿后
- 约 **2 个工作日**内邮件收到永久 **7 位 manuscript code**（形如 `AB12345`）
- 状态查询：<https://authors.aps.org/Submissions/status/>（需 code + 第一作者姓）
- 之后可随时邮件编辑部：`pre@aps.org`；支持：`help@aps.org`
- 若判不适合，编辑可能建议 **transfer** 到其他 PR 刊物（接不接受在你）

## 12. 可能后续被要求提供（送审中/录用后）
- 源文件（REVTeX）：`_submission\SURD-PRE-LaTeX-Submission.zip`
- 复现包：`_submission\03_supplementary\`（`ReproducibilityScripts.zip`、`requirements.txt`、`SupplementaryTables.csv`）

## 附：与官方要求对照（自检 ✓）
- [x] 首次投稿 = 单一 PDF（正文含图）+ 补充材料单独 PDF
- [x] Abstract 312 词（< 500 词；非 PRL 无 600 字符限制）
- [x] 参考文献**带标题**（PRE 明确鼓励）
- [x] Data Availability Statement：正文有 + 系统另填（上面第 6 步）
- [x] AI 使用声明在正文 Acknowledgments（APS 要求"在论文中披露"）
- [x] Cover Letter 含：上下文 / 关键结果 / 投稿史 / 推荐-回避审稿人
- [x] 通讯作者 ORCID 就绪；正文自带单位与邮箱脚注
- [x] 仅 6 处 Underfull \hbox（排版松紧，纯视觉，**无 Overfull、无未定义引用**，可忽略）
