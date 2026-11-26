import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Quartz 4 Configuration
 *
 * See https://quartz.jzhao.xyz/configuration for more information.
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "数学知识库", // 可以改为你的标题
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: {
      provider: "plausible",
    },
    locale: "zh-CN", // 设置为中文
    baseUrl: "math-knowledge-base.xiaolvyoudiancai.workers.dev",
    ignorePatterns: [
      "private",
      "templates",
      ".obsidian",
      ".trash",
      "图形演示文件", // Excalidraw 绘图数据，网页无法渲染，整目录排除
      "0 每日一题/试卷", // 真题扫描 PDF：体积大、耗流量，且有版权风险
      "0 每日一题/_scripts", // 内部脚本，不属于笔记
    ],
    defaultDateType: "modified",
    
    // quartz.config.ts 的 theme 区域
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true, // 字体从 CDN 直连，不在构建期下载（本地构建也能跑通）
      typography: {
        header: "Noto Serif SC", // 推荐使用思源宋体作为学术标题
        body: "Noto Sans SC",    // 思源黑体作为正文，清晰易读
        code: "Fira Code",       // 优雅的等宽代码字体
      },
      colors: {
        lightMode: {
          light: "#161618",         // 深色背景保持不变
          lightgray: "#393639",     // 边框和代码块背景
          gray: "#646464",          // 关系图连线颜色
          darkgray: "#d4d4d4",      // 正文默认颜色
          dark: "#E5DEBF",          // 默认高亮文本
          secondary: "#3BB073",     // ⬅️ 核心更改：你的主题绿 (控制目录高亮、大标题、普通双链)
          tertiary: "#2e8b5b",      // ⬅️ 悬停色：稍微深一点的绿 (鼠标放上去的颜色)
          highlight: "rgba(59, 176, 115, 0.15)", // ⬅️ 选中文本时的半透明绿背景
          textHighlight: "rgba(59, 176, 115, 0.4)", // 文本强高亮背景
        },
        darkMode: {
          light: "#161618",         // 深色背景保持不变
          lightgray: "#393639",     // 边框和代码块背景
          gray: "#646464",          // 关系图连线颜色
          darkgray: "#d4d4d4",      // 正文默认颜色
          dark: "#E5DEBF",          // 默认高亮文本
          secondary: "#3BB073",     // ⬅️ 核心更改：你的主题绿 (控制目录高亮、大标题、普通双链)
          tertiary: "#2e8b5b",      // ⬅️ 悬停色：稍微深一点的绿 (鼠标放上去的颜色)
          highlight: "rgba(59, 176, 115, 0.15)", // ⬅️ 选中文本时的半透明绿背景
          textHighlight: "rgba(59, 176, 115, 0.4)", // 文本强高亮背景
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: true }), // 开启 HTML 嵌入以支持 iframe
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex" }), // 确保数学公式引擎正常
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
    ],
  },
}

export default config