# Olivaw pitch

Hero-section prototypes for the olivaw.ai rebuild pitch (hero, problem section, loader).

**Current direction:** `Olivaw hero preview5.html`. Full context, decisions and next steps: [CONTEXT.md](CONTEXT.md).

```bash
python3 -m http.server 8765 --bind 127.0.0.1
# open http://127.0.0.1:8765/Olivaw%20hero%20preview5.html in Chrome (needs WebGL + internet for the GSAP/Three.js CDN)
```

Preview 5 is generated: `python3 tools/make_p5.py "Olivaw hero preview1.html" "Olivaw hero preview2.html" "Olivaw hero preview5.html"`.
