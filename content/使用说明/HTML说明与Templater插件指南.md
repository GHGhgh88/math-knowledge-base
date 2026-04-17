# 核心功能总览

| **标签**          | **作用**          | 视觉效果                                                       | **简要说明实现方式**                                         |
| --------------- | --------------- | ---------------------------------------------------------- | ---------------------------------------------------- |
| `<div>`         | **外部容器 (大纸箱)**  | (无边框时透明，相当于分出一个独立的区块)                                      | 它本身没有任何样式，纯粹为了把一堆元素“打包”在一起，方便统一加背景色或并排显示。            |
| `<span>`        | **行内容器 (小塑料袋)** | 一段话中的<span style="color:red;">红色文字</span>                  | 与 div 类似，但它**不会换行**，专门用来给句子里的某几个字单独改颜色或加背景。          |
| `<kbd>`         | **按键/标签样式**     | 请按 <kbd>Enter</kbd> 键                                      | 浏览器原生自带样式的标签，会呈现出一个带有轻微立体感和等宽字体的“小方块”，非常适合做年份或标签。    |
| `<table>`       | **表格框架**        | (见下方展开说明)                                                  | 创建一个比 Markdown 自由度更高的表格，可以隐去边框，用来做对齐。                |
| `<tr>` & `<td>` | **表格的行与列**      | (见下方展开说明)                                                  | `tr` (Table Row) 代表一行；`td` (Table Data) 代表这一行里的一个格子。 |
| `<a>`           | **超级链接**        | <a href="[https://bing.com](https://bing.com/)">点击前往必应</a> | `href` 属性里放网址，中间放显示的文字。用来做文献的外部跳转。                   |
| `<details>`     | **折叠面板**        | (见下方展开说明)                                                  | 创造一个可以点击展开/收起的交互式区域。                                 |
| `<summary>`     | **折叠面板标题**      | (见下方展开说明)                                                  | 必须放在 `<details>` 内部的第一行，作为默认显示在外面、可被点击的标题。           |

| **功能方向**    | **视觉/排版效果**                     | **核心实现方式**                                |
| ----------- | ------------------------------- | ----------------------------------------- |
| **动态元数据徽章** | 生成类似 GitHub 或 Notion 的彩色状态、日期标签 | `<kbd>` 或 `<span>` 标签 + `tp.date.now()`   |
| **高阶多栏排版**  | 实现分栏并排显示（如左侧理论推导，右侧代码实现）        | `<div style="display: flex;">` + 变量注入     |
| **交互式信息卡片** | 通过弹窗询问信息，自动拼装成精美的学术/项目卡片        | `tp.system.prompt()` + HTML 表格/DIV 嵌套     |
| **自动化折叠面板** | 默认折叠冗长的代码、报错日志或复杂的推导过程          | `<details>` 标签 + `tp.file.selection()` 包裹 |

# 详细功能解析与代码示例
### 1. 动态元数据徽章
**详细介绍：**
Markdown 默认的纯文本在视觉上缺乏层级。利用 HTML 的行内标签（如 `<span>` 或 `<kbd>`）结合简单的内联 CSS，可以制作出圆角、带背景色的徽章。配合 Templater 自动获取当天的日期、星期或笔记所在文件夹，可以让每次新建笔记时，头部自动生成极其规范且美观的元数据展示区。

**功能用法：**
将下方代码放入你的日记或日常笔记模板的顶部。

**代码示例：**
```html
<div style="margin-bottom: 20px;">
  <span style="background-color: #e6f4ea; color: #1e8e3e; padding: 4px 8px; border-radius: 4px; font-size: 0.9em; font-weight: bold;">
    📅 日期: <% tp.date.now("YYYY-MM-DD") %>
  </span>
  <span style="background-color: #fce8e6; color: #d93025; padding: 4px 8px; border-radius: 4px; font-size: 0.9em; font-weight: bold; margin-left: 10px;">
    📁 目录: <% tp.file.folder(true) %>
  </span>
</div>
```

> [!example] 效果说明
> 
> 新建笔记时，上方会自动生成两个彩色的小药丸形状的徽章，左侧为绿色的当前日期，右侧为红色的当前笔记所在文件夹路径。无需手动排版，视觉极其清爽。

### 2. 高阶多栏排版
**详细介绍：**
Markdown 最大的痛点之一是绝对的“从上到下”流式布局。在进行跨学科学习或数值分析时，经常需要“左边看理论公式，右边看 Python 代码”。通过 HTML 的 Flexbox 弹性盒子布局，结合 Templater 的光标定位或内容生成，可以轻松实现双栏甚至三栏布局。

**功能用法**
在需要分栏的地方插入包裹用的 `<div>` 标签，并利用 `width` 控制左右比例。

**代码示例：**
```HTML
<div style="display: flex; gap: 20px; align-items: flex-start;">
  
  <div style="flex: 1; border: 1px solid #ddd; padding: 15px; border-radius: 8px;">
    <h3 style="margin-top:0;">📝 理论与公式</h3>
    <% tp.file.cursor(1) %>
  </div>

  <div style="flex: 1; background-color: #f5f5f5; padding: 15px; border-radius: 8px;">
    <h3 style="margin-top:0;">💻 算法实现</h3>
    <% tp.file.cursor(2) %>
  </div>

</div>
```

> [!example] 效果说明
> 
> 使用此模板后，页面会自动生成左右均分的两个区块（带圆角和边框）。Templater 的 `<% tp.file.cursor(1) %>` 会让新建笔记后，你的输入光标自动停在左侧理论区；填完后按 `Tab` 键，光标会自动跳到右侧代码区，完美契合左右对照的输入心流。

### 3. 交互式信息卡片
**详细介绍：**
在进行文献阅读或项目管理时，往往需要记录大量标准化的结构信息（如作者、年份、期刊、开源链接等）。单纯手写容易遗漏，而利用 Templater 的 `system.prompt()` 功能，可以在创建笔记时弹出一个个对话框让你输入信息，然后将其无缝填入一段预设好的精美 HTML 结构卡片中。

**功能用法：**
将下述代码设为“文献阅读”模板，并在触发 Templater 时执行。

**代码示例：**
```HTML
<%*
// 1. 弹出输入框获取用户数据
let paperTitle = await tp.system.prompt("📚 请输入文献标题:");
let paperAuthor = await tp.system.prompt("👨‍🔬 请输入作者:");
let paperYear = await tp.system.prompt("📅 请输入发表年份:");
let paperLink = await tp.system.prompt("🔗 请输入 DOI 或 PDF 链接:");
-%>

<div style="border-left: 4px solid #4a90e2; background-color: #f9fbfd; padding: 15px 20px; margin-bottom: 20px; border-radius: 0 8px 8px 0; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
  <h2 style="margin: 0 0 10px 0; color: #2c3e50;"><% paperTitle %></h2>
  <table style="border: none; margin: 0; width: 100%; text-align: left;">
    <tr style="border: none;">
      <td style="border: none; padding: 4px 0; width: 60px;"><b>作者:</b></td>
      <td style="border: none; padding: 4px 0;"><% paperAuthor %></td>
    </tr>
    <tr style="border: none;">
      <td style="border: none; padding: 4px 0;"><b>年份:</b></td>
      <td style="border: none; padding: 4px 0;"><kbd><% paperYear %></kbd></td>
    </tr>
    <tr style="border: none;">
      <td style="border: none; padding: 4px 0;"><b>链接:</b></td>
      <td style="border: none; padding: 4px 0;"><a href="<% paperLink %>" target="_blank">点击跳转</a></td>
    </tr>
  </table>
</div>

## 核心要点提取
- 
```

> [!example] 效果说明
> 
> 当你应用此模板时，屏幕中央会依次弹出四个输入框询问文献信息。填完后，一篇带有高度定制化、带左侧粗边框和阴影的学术资料卡片的笔记就会瞬间生成，彻底告别繁琐的手动排版。

## 4. 自动化折叠面板
**详细介绍：**
在整理数学证明、超长的 Python 数据清洗代码或是无关紧要的报错日志时，如果全部摊开会让笔记变得极其冗长且难以抓取重点。HTML 原生的 `<details>` 标签支持原生的折叠功能，结合 Templater 的“选中文字包裹”功能，可以实现一键折叠选中的长文本。

**功能用法：**
创建一个名为 `折叠代码块` 的模板，并将其绑定到一个快捷键上。在正文中选中你想折叠的大段文字或代码，然后按下该快捷键。

**代码示例：**
```HTML
<%* let title = await tp.system.prompt("请输入折叠面板的标题 (例如: 证明过程 / 源码):", "查看详细推导与代码"); 
-%>
<details style="background-color: #fdfdfd; border: 1px solid #eaeaea; border-radius: 6px; padding: 10px 15px; margin: 10px 0;">
  <summary style="font-weight: bold; cursor: pointer; color: #555; outline: none;"><% title %></summary>
  <div style="margin-top: 15px;">
  
<% tp.file.selection() %>

  </div>
</details>
```

> [!example] 效果说明
> 
> 你选中了一段长达 100 行的代码，按下快捷键，输入“点击查看蒙特卡洛模拟源码”。这 100 行代码会瞬间被包裹进一个优雅的带边框折叠框中。平时它只占一行空间，需要研究细节时点击箭头即可展开。

