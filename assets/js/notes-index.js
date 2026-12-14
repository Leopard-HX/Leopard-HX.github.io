/*
 * /notes/ 索引页的交互（_pages/notes.html，由 _includes/head.html 在 page.notes_index 时加载）
 *
 *   - 搜索：实时过滤标题、英文原题、arXiv 编号，多个词按「且」匹配；搜主题名时整个主题都显示。
 *     「/」聚焦，Enter 打开第一条，↑↓ 在结果间移动，Esc 清除；搜索词同步到网址 ?q=。
 *   - 主题默认收起；展开 / 收起状态记在 localStorage（读写失败就当没有，页面照常）。
 *   - 主题标签：点了展开并滚到该主题；滚动时高亮当前主题；工具条吸顶时加阴影。
 *
 * 渐进增强：脚本没加载时目录就是一份完整的静态列表（搜索框和「Expand all」由 CSS 隐藏）。
 */
(function () {
  "use strict";

  var root = document.querySelector("[data-ni]");
  if (!root) return;

  var slice = function (list) { return Array.prototype.slice.call(list); };
  var input = root.querySelector("#ni-q");
  var box = root.querySelector(".ni-search");
  var clearBtn = root.querySelector(".ni-search__clear");
  var status = root.querySelector("#ni-status");
  var empty = root.querySelector(".ni-empty");
  var toolbar = root.querySelector(".ni-toolbar");
  var nav = root.querySelector(".ni-topics");
  var masthead = document.querySelector(".masthead");
  var chips = slice(root.querySelectorAll(".ni-chip"));
  var blocks = slice(root.querySelectorAll("[data-ni-block]"));
  var topics = blocks.filter(function (b) { return b.hasAttribute("data-ni-topic"); });
  var items = slice(root.querySelectorAll("[data-ni-item]"));
  var allDetails = slice(root.querySelectorAll("details"));
  var defaultStatus = status.textContent;
  var KEY = "notes-index:open";
  var searching = false, snapshot = null;

  function norm(s) { return (s || "").normalize("NFKC").toLowerCase(); }
  function det(b) { return b.querySelector(":scope > details"); }
  function countVisible(scope) { return scope.querySelectorAll("[data-ni-item]:not([hidden])").length; }
  function plural(n, word) { return n + " " + word + (n === 1 ? "" : "s"); }

  items.forEach(function (it) {
    it._hay = norm((it.getAttribute("data-k") || "") + " " + it.textContent);
    it._hl = slice(it.querySelectorAll("[data-hl]")).map(function (el) { return [el, el.textContent]; });
  });
  blocks.forEach(function (b) {
    b._hay = norm(b.getAttribute("data-k") || "");
    b._items = slice(b.querySelectorAll("[data-ni-item]"));
    b._hl = slice(b.querySelectorAll("[data-hl-topic]")).map(function (el) { return [el, el.textContent]; });
    b._meta = b.querySelector(".ni-topic__meta");
    b._metaText = b._meta ? b._meta.textContent : "";
  });
  /* 搜索时把「Papers 6」「6 papers · 15 notes」换成匹配数，清除后还原 */
  var counters = slice(root.querySelectorAll("[data-ni-group]")).map(function (g) {
    var c = g.querySelector(".ni-group__n");
    return { g: g, el: c, text: c ? c.textContent : "" };
  });

  /* ---------- 记住每个主题的展开 / 收起 ---------- */

  function readState() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function writeState() {
    if (searching) return;
    var s = {};
    topics.forEach(function (t) { s[t.id] = det(t).open; });
    try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* 隐私模式等：不记就是了 */ }
  }
  var saved = readState();
  topics.forEach(function (t) {
    if (Object.prototype.hasOwnProperty.call(saved, t.id)) det(t).open = !!saved[t.id];
    det(t).addEventListener("toggle", writeState);
  });

  function openFromHash() {
    var id = "";
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { return; }
    var t = id && document.getElementById(id);
    if (t && t.hasAttribute("data-ni-topic")) det(t).open = true;
  }
  openFromHash();
  window.addEventListener("hashchange", openFromHash);

  /* ---------- 搜索 ---------- */

  function escRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

  /* 把匹配到的片段包进 <mark>；用 DOM 节点拼，不走 innerHTML */
  function paint(pairs, re) {
    pairs.forEach(function (p) {
      var el = p[0], text = p[1], frag = null, last = 0, m;
      if (re) {
        re.lastIndex = 0;
        while ((m = re.exec(text))) {
          if (!m[0]) { re.lastIndex++; continue; }
          frag = frag || document.createDocumentFragment();
          if (m.index > last) frag.appendChild(document.createTextNode(text.slice(last, m.index)));
          var mk = document.createElement("mark");
          mk.textContent = m[0];
          frag.appendChild(mk);
          last = m.index + m[0].length;
        }
      }
      if (!frag) {
        if (el._painted) { el.textContent = text; el._painted = false; }
        return;
      }
      if (last < text.length) frag.appendChild(document.createTextNode(text.slice(last)));
      el.textContent = "";
      el.appendChild(frag);
      el._painted = true;
    });
  }

  function syncUrl(q) {
    try {
      var u = new URL(location.href);
      if (q) u.searchParams.set("q", q); else u.searchParams.delete("q");
      history.replaceState(history.state, "", u);
    } catch (e) { /* 老浏览器：不同步网址 */ }
  }

  function reset() {
    if (!searching) return;
    searching = false;
    root.classList.remove("is-searching");
    items.forEach(function (it) { it.hidden = false; paint(it._hl, null); });
    blocks.forEach(function (b) {
      b.hidden = false;
      paint(b._hl, null);
      if (b._meta) b._meta.textContent = b._metaText;
    });
    counters.forEach(function (c) { if (c.el) c.el.textContent = c.text; });
    slice(root.querySelectorAll("[data-ni-group], .ni-subgroup, .ni-attach")).forEach(function (g) { g.hidden = false; });
    allDetails.forEach(function (d, i) { d.open = snapshot[i]; });
    snapshot = null;
    status.textContent = defaultStatus;
    empty.hidden = true;
  }

  function run() {
    var raw = input.value.trim();
    box.classList.toggle("has-value", !!input.value);
    clearBtn.hidden = !input.value;
    syncUrl(raw);
    var terms = norm(raw).split(/\s+/).filter(Boolean);
    if (!terms.length) { reset(); return; }
    if (!searching) {
      snapshot = allDetails.map(function (d) { return d.open; });
      searching = true;
      root.classList.add("is-searching");
    }
    var re = new RegExp(terms.map(escRe).join("|"), "gi");
    var has = function (hay) { return terms.every(function (w) { return hay.indexOf(w) > -1; }); };
    var n = 0;
    blocks.forEach(function (b) {
      var whole = !!b._hay && has(b._hay);           /* 搜的是主题名 → 整个主题都显示 */
      b._items.forEach(function (it) {
        var hit = whole || has(it._hay);
        it.hidden = !hit;
        if (hit) n++;
        paint(it._hl, hit ? re : null);
      });
      paint(b._hl, whole ? re : null);
      var c = countVisible(b);
      b.hidden = c === 0;
      if (c && det(b)) det(b).open = true;
      if (b._meta) b._meta.textContent = c + (c === 1 ? " match" : " matches");
      slice(b.querySelectorAll("[data-ni-group], .ni-subgroup, .ni-attach")).forEach(function (g) {
        var v = countVisible(g) > 0;
        g.hidden = !v;
        if (v && g.tagName === "DETAILS") g.open = true;
      });
    });
    counters.forEach(function (c) { if (c.el) c.el.textContent = countVisible(c.g); });
    status.textContent = n ? plural(n, "result") + " · Enter opens the first · Esc clears" : "No results";
    empty.hidden = n > 0;
  }

  input.addEventListener("input", run);
  clearBtn.addEventListener("click", function () { input.value = ""; run(); input.focus(); });

  /* ---------- 键盘 ---------- */

  function resultLinks() {
    return slice(root.querySelectorAll("[data-ni-primary]")).filter(function (a) { return a.offsetParent !== null; });
  }
  input.addEventListener("keydown", function (e) {
    var links;
    if (e.key === "Enter") {
      links = resultLinks();
      if (links[0] && input.value.trim()) { e.preventDefault(); links[0].click(); }
    } else if (e.key === "ArrowDown") {
      links = resultLinks();
      if (links[0]) { e.preventDefault(); links[0].focus(); }
    } else if (e.key === "Escape") {
      if (input.value) { e.preventDefault(); input.value = ""; run(); } else { input.blur(); }
    }
  });
  root.addEventListener("keydown", function (e) {
    if (e.target === input || (e.key !== "ArrowDown" && e.key !== "ArrowUp" && e.key !== "Escape")) return;
    var links = resultLinks(), i = links.indexOf(e.target);
    if (i < 0) return;
    e.preventDefault();
    if (e.key === "Escape") { input.focus(); return; }
    var j = i + (e.key === "ArrowDown" ? 1 : -1);
    if (j < 0) input.focus(); else if (j < links.length) links[j].focus();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "/" || e.metaKey || e.ctrlKey || e.altKey) return;
    var t = e.target, tag = t && t.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (t && t.isContentEditable)) return;
    e.preventDefault();
    input.focus();
    input.select();
  });

  /* ---------- 主题跳转、全部展开 / 收起 ---------- */

  function clearSearch() { if (input.value) { input.value = ""; run(); } }

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  chips.forEach(function (c) {
    c.addEventListener("click", function (e) {
      var t = document.getElementById(c.getAttribute("href").slice(1));
      if (!t) return;
      /* 站点的 jQuery smoothScroll 绑在所有 <a> 上，偏移只算了 masthead，会被吸顶工具条挡住；
         这里自己滚（scrollIntoView 会用 CSS 的 scroll-margin-top），并拦住它 */
      e.preventDefault();
      e.stopImmediatePropagation();
      clearSearch();
      if (det(t)) det(t).open = true;
      pinned = t.id;
      current = undefined;
      t.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
      try { history.pushState(history.state, "", "#" + encodeURIComponent(t.id)); } catch (err) { /* 忽略 */ }
      onScroll();
    });
  });
  /* toggle 事件是异步派发的，这里直接存一次，免得点完马上离开页面时没记住 */
  root.querySelector("[data-ni-expand]").addEventListener("click", function () {
    clearSearch();
    topics.forEach(function (t) { det(t).open = true; });
    writeState();
  });
  root.querySelector("[data-ni-collapse]").addEventListener("click", function () {
    clearSearch();
    topics.forEach(function (t) { det(t).open = false; });
    writeState();
  });

  /* ---------- 吸顶位置、阴影、当前主题高亮 ---------- */

  /* masthead 是 position: fixed，高度随窗口宽度变化，所以量出来交给 CSS：
     --ni-sticky-top 给工具条的 top，--ni-toolbar-h 给主题的 scroll-margin-top */
  function stickyTop() {
    if (!masthead || getComputedStyle(masthead).position !== "fixed") return 0;
    return masthead.getBoundingClientRect().height;
  }
  function measure() {
    root.style.setProperty("--ni-sticky-top", stickyTop() + "px");
    root.style.setProperty("--ni-toolbar-h", toolbar.offsetHeight + "px");
  }

  var ticking = false, current = null, pinned = null;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      var tb = toolbar.getBoundingClientRect();
      toolbar.classList.toggle("is-stuck", tb.top <= stickyTop() + 0.5 && window.scrollY > 0);
      var line = tb.bottom + 32, active = null;
      topics.forEach(function (t) { if (!t.hidden && t.getBoundingClientRect().top <= line) active = t; });
      var id = active ? active.id : null;
      /* 点过的主题只要还在屏幕上就保持高亮：页尾的短主题滚不到判定线，否则会高亮成上一个 */
      if (pinned) {
        var pt = document.getElementById(pinned), pr = pt && pt.getBoundingClientRect();
        if (pr && !pt.hidden && pr.top < window.innerHeight && pr.bottom > tb.bottom) id = pinned; else pinned = null;
      }
      if (id === current) return;
      current = id;
      chips.forEach(function (c) {
        var on = id !== null && c.getAttribute("href") === "#" + id;
        c.classList.toggle("is-active", on);
        if (on) {
          c.setAttribute("aria-current", "location");
          /* 窄屏下标签是横向滚动的一行：把当前标签滚进视野 */
          var l = c.offsetLeft - nav.offsetLeft, r = l + c.offsetWidth;
          if (l < nav.scrollLeft) nav.scrollLeft = l - 12;
          else if (r > nav.scrollLeft + nav.clientWidth) nav.scrollLeft = r - nav.clientWidth + 12;
        } else {
          c.removeAttribute("aria-current");
        }
      });
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", function () { measure(); onScroll(); });
  measure();
  onScroll();

  try {
    var q0 = new URLSearchParams(location.search).get("q");
    if (q0) { input.value = q0; run(); }
  } catch (e) { /* 忽略 */ }
})();
