/* TikZJax integration for Quartz.
 *
 * Quartz renders ```tikz fenced blocks as:
 *   <figure data-rehype-pretty-code-figure><pre data-language="tikz">...</pre></figure>
 * TikZJax (https://tikzjax.com) instead needs a <script type="text/tikz"> whose
 * content is the *body* only, because the CDN bundle preloads
 *   \documentclass[margin=0pt]{standalone}\def\pgfsysdriver{pgfsys-ximera.def}\usepackage{tikz}
 * and executes the script content inside that document.  So we:
 *   - strip the \begin{document}/\end{document} wrapper the notes use,
 *   - keep \usetikzlibrary/\tikzset/... (valid in the body) but drop
 *     \usepackage/\documentclass (preamble-only),
 *   - prefer the tikzpicture environment when present.
 *
 * Conversion is lazy (only pages that really contain TikZ load the 7 MB CDN
 * bundle) and re-runs on Quartz SPA "nav" events.
 */
(function () {
  var TIKZ_BLOCK = 'pre[data-language="tikz"], code[data-language="tikz"]'

  function extractBody(src) {
    if (!src) return ""
    var lines = src.replace(/\r/g, "").split("\n")
    var kept = []
    for (var i = 0; i < lines.length; i++) {
      var L = lines[i]
      if (/^\s*\\begin\{document\}/.test(L)) continue
      if (/^\s*\\end\{document\}/.test(L)) continue
      if (/^\s*\\documentclass/.test(L)) continue
      if (/^\s*\\usepackage/.test(L)) continue
      kept.push(L)
    }
    var body = kept.join("\n").trim()
    var m = body.match(/\\begin\{tikzpicture\}[\s\S]*\\end\{tikzpicture\}/)
    if (m) {
      var pre = body.slice(0, m.index).trim()
      return (pre ? pre + "\n" : "") + m[0]
    }
    return body
  }

  var tikzLoading = false
  function ensureTikzJax() {
    if (window.__tikzJaxReady || tikzLoading) return
    if (document.getElementById("tikzjax-js")) return
    tikzLoading = true
    if (!document.getElementById("tikzjax-fonts")) {
      var l = document.createElement("link")
      l.id = "tikzjax-fonts"
      l.rel = "stylesheet"
      l.type = "text/css"
      l.href = "https://tikzjax.com/v1/fonts.css"
      document.head.appendChild(l)
    }
    var sc = document.createElement("script")
    sc.id = "tikzjax-js"
    sc.src = "https://tikzjax.com/v1/tikzjax.js"
    sc.onload = function () {
      window.__tikzJaxReady = true
    }
    document.head.appendChild(sc)
  }

  function convert() {
    var nodes = document.querySelectorAll(TIKZ_BLOCK)
    if (!nodes.length) return false
    nodes.forEach(function (node) {
      var isPre = node.tagName === "PRE"
      var code = isPre ? node.querySelector("code") || node : node
      var container = isPre ? node : node.parentElement
      var body = extractBody(code.textContent || "")
      if (!body.trim()) return
      var s = document.createElement("script")
      s.type = "text/tikz"
      s.textContent = body
      var target = (container && container.closest && container.closest("figure")) || container
      if (target && target.replaceWith) target.replaceWith(s)
    })
    return true
  }

  function run() {
    if (convert()) ensureTikzJax()
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run)
  } else {
    run()
  }
  document.addEventListener("nav", run)
})()
