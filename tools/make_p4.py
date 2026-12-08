import sys, re

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"expected {count} of {old[:70]!r}, found {n}"
    s = s.replace(old, new)


# ---------------------------------------------------------------- CSS
rep('radial-gradient(30% 30% at 66% 92%, rgba(0,108,245,.10), rgba(0,108,245,0) 70%); }',
    'radial-gradient(30% 30% at 66% 92%, rgba(0,108,245,.10), rgba(0,108,245,0) 70%),\n'
    '    linear-gradient(to top, rgba(0,108,245,.07), rgba(0,108,245,0) 26%); }')

# headline lockup anchored bottom-left (preview 2's restraint), bigger type
rep('.copy { position: fixed; left: 64px; top: 50%; transform: translateY(-47%); width: 500px; z-index: 4; pointer-events: none; }',
    '.copy { position: fixed; left: 64px; bottom: 128px; width: 620px; z-index: 4; pointer-events: none; }')
rep('h1 { font-family: var(--display); font-weight: 500; font-size: 70px; line-height: 1.02; letter-spacing: -0.035em; }',
    'h1 { font-family: var(--display); font-weight: 500; font-size: clamp(50px, 5.4vw, 82px); line-height: 1.0; letter-spacing: -0.04em; }')

# operator panel: one rolling line instead of a full log
rep('.log .p-list { height: 206px; overflow: hidden; position: relative; }',
    '.log .p-list { height: 66px; overflow: hidden; position: relative; }\n'
    '  .log .p-list .row { position: absolute; left: 8px; right: 8px; top: 6px; }')

rep('.intro-hide { opacity: 0; }', '''/* ---------- maker strip ---------- */
  .makers { position: fixed; left: 0; right: 0; bottom: 0; height: 76px; z-index: 4; display: flex; align-items: center; gap: 32px; padding: 0 0 0 64px;
    border-top: 1px solid var(--hair); background: linear-gradient(rgba(241,245,250,0), rgba(241,245,250,.85) 40%); }
  .mk-l { flex: none; font-family: var(--mono); font-size: 11px; letter-spacing: .06em; text-transform: uppercase; color: var(--faint); }
  .mk-track { flex: 1; overflow: hidden; -webkit-mask-image: linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent); mask-image: linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent); }
  .mk-run { display: flex; width: max-content; animation: marquee 38s linear infinite; }
  .mk-run span { font-family: var(--display); font-size: 21px; font-weight: 600; letter-spacing: .01em; color: var(--navy); opacity: .38; padding: 0 30px; white-space: nowrap; transition: opacity .3s; }
  .mk-run span.on { opacity: .95; color: var(--blue); }
  @keyframes marquee { to { transform: translateX(-50%); } }

  @media (max-width: 1100px) {
    .copy { left: 28px; right: 28px; width: auto; top: 104px; bottom: auto; }
    .log { display: none; }
    .makers { padding-left: 28px; }
  }
  @media (prefers-reduced-motion: reduce) { .mk-run { animation: none; } }

  .intro-hide { opacity: 0; }''')

# ---------------------------------------------------------------- markup
# drop invented stats
s, n = re.subn(r'\s*<div class="works intro-hide">.*?</div>\s*</div>', '', s, count=1, flags=re.S)
assert n == 1, "works block"
rep('<div class="p-list" id="logList"><div class="fade-b"></div></div>', '<div class="p-list" id="logList"></div>')
# no drag hint: the hero should not ask for work
s, n = re.subn(r'<div class="hint intro-hide" id="hint">.*?</div>\n', '', s, count=1, flags=re.S)
assert n == 1, "hint"

MAKERS = ["Pudu", "Gausium", "KEENON", "Lionsbot", "Cenobots", "TASKI", "Autoxing"]
run = "".join(f'<span data-m="{m.lower()}">{m}</span>' for m in MAKERS)
rep('<div class="pre" id="pre">',
    '<div class="makers intro-hide" id="makers">\n'
    '  <span class="mk-l">Works with robots from</span>\n'
    f'  <div class="mk-track"><div class="mk-run">{run}{run}</div></div>\n'
    '</div>\n\n<div class="pre" id="pre">')

# ---------------------------------------------------------------- script
# 1) the operator line: roll the new event in, the old one out
old_log = re.search(r'function logRow\(kind, html, tags\) \{.*?\n\}\n', s, flags=re.S)
assert old_log
s = s.replace(old_log.group(0), '''function logRow(kind, html, tags) {
  const row = document.createElement("div"); row.className = "row fresh";
  row.innerHTML = `<div class="ico ${kind}">${GLYPH[kind]}</div><div><div class="r-txt">${html}</div><div class="r-sub">${tags.map((t) => `<span class="tag${t === "AI" ? " ai" : ""}">${t === "AI" ? "Handled by AI" : t}</span>`).join("")}</div></div><div class="r-time">${stamp()}</div>`;
  const prev = [...logList.querySelectorAll(".row")];
  prev.forEach((p) => gsap.to(p, { yPercent: -110, opacity: 0, duration: 0.4, ease: "power3.in", onComplete: () => p.remove() }));
  logList.appendChild(row);
  gsap.fromTo(row, { yPercent: 110, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.6, ease: "power3.out", delay: prev.length ? 0.12 : 0 });
  setTimeout(() => row.classList.remove("fresh"), 1600);
  if (tags.includes("AI")) { handled++; document.getElementById("handled").textContent = handled; }
  // light up the maker named in this event in the strip
  document.querySelectorAll(".mk-run span").forEach((m) => m.classList.toggle("on", tags.some((t) => t.toLowerCase() === m.dataset.m)));
}
''')

# 2) one story robot talks; the rest of the building works quietly
rep('      signal("pause", at(r), "Paused · guests passing", "<b>R-05</b> paused for guests in the <b>lobby</b>", ["Gausium", "AI"]);\n', '')
rep('      signal("ok", at(r), "Resumed cleaning", "<b>R-05</b> resumed cleaning, lobby clear", ["Gausium", "AI"]);\n', '')
rep('    yield signal("ok", at(r), `Order served · table ${n}`, `<b>R-07</b> served table ${n} in the <b>café</b>`, ["KEENON", "AI"]);\n', '')
rep('    yield signal("batt", at(r), "Battery 19% · sent to dock", "<b>R-09</b> at 19%, sent to charge. Tasks moved to R-11", ["Pudu", "AI"]);\n', '')

# 3) only the story robot's link to the core reads; the others are a whisper
rep('linksOn * ((r === hoverBot || r === selected) ? 0.9 : 0.28)',
    'linksOn * ((r === hoverBot || r === selected) ? 0.9 : (r === robots[0] ? 0.5 : 0.1))')

# 4) building takes the upper right, clear of the lockup and the strip
rep('{ l: W * 0.445, r: W * 0.8, t: H * 0.115, b: H * 0.97 }',
    '{ l: W * 0.42, r: W * 0.86, t: H * 0.1, b: H * 0.88 }')
rep('{ l: W * 0.06, r: W * 0.94, t: H * 0.38, b: H * 0.97 }',
    '{ l: W * 0.06, r: W * 0.94, t: H * 0.5, b: H * 0.9 }')

# 5) intro: strip replaces the stats, no hint
rep('.fromTo(".works", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.7, ease: "power3.out" }, 2.15)',
    '.fromTo("#makers", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.8, ease: "power3.out" }, 2.3)')
rep('.to("#hint", { opacity: 1, duration: 0.6 }, 3.4)', '')

open(dst, "w", encoding="utf-8").write(s)
print("wrote", dst, len(s))
