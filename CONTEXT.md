# Olivaw pitch — context & handoff

Where the work stands, what was decided and why, and how to pick it up again.
Last updated: 2026-12-08.

## The job

We're pitching a rebuild of **olivaw.ai** to a potential client. The pitch has three pieces:

1. **Hero section** ← current focus (direction now chosen: preview 5)
2. **Problem section** ← next
3. **Loader** ← exists inside every preview, keep refining it alongside the hero

The client's live site: <https://www.olivaw.ai/> (home) and <https://www.olivaw.ai/product#platform>.

## What Olivaw is (from their live site)

- Eyebrow: "The AI operator for service robotics". Their H1: "AI that keeps robot operations running".
- Pitch: connect, orchestrate and operate robots from different manufacturers, across buildings, use cases and locations.
- Their own strongest line is in the **problem** section: **"Your robots work. Just rarely together."**
  - Stuck at the door (doors/lifts don't open for robots) · In each other's way · Errors in five apps.
  - "450+ robot makers and 100+ humanoid makers, each with its own interface and cloud platform."
  - Integration repeated per site, knowledge lost when a robot is replaced, lift/door integrations tied to a brand.
  - Three audiences: if you **build** robots / **run** robots / **deploy** robots.
- Other sections: Connect / Control / Upskill; "The calm layer between every robot and every building"; "Robots move. Buildings respond."; QR digital profile per robot; promise → proof (ROI); security layer by layer; products; 3-step get started.
- Makers named on their site: Pudu, Gausium, KEENON, Lionsbot, Cenobots, TASKI, Autoxing (plus a few more logos). Lift maker used in our demos: KONE.
- Real figures they use: 450+ robot makers (the problem stat), 8,000+ robots (product page). **Don't invent stats.**
- Their visual language today: bright sky-blue, photographic 3D render of a glass building with real robots, a floating "Robot fleet" dashboard, a "Door opens" chip, and a maker logo strip.

## Brand tokens used in the previews

- Blue `#006CF5` (accent), blue-300 `#5AA3FF`, blue-50 `#EDF4FF`.
- **Blacks: Chinese black `#141414`** (preview 5; set via `--navy`). The older previews use navy `#071426`.
  - If "Chinese black" should be the darker grey-black `#161718` instead, it's a one-line swap of `--navy` plus the same hex in the generator.
- Greys still slightly blue-tinted: muted `#4F5C6E`, faint `#8D9AAD` (could be neutralised to sit better with `#141414`).
- Type: **Geologica** (display), **Roboto** (UI), **Roboto Mono** (labels). All embedded as base64 in each HTML file.
- Logo + "O" mark: two SVG halves (blue + black), taken from the olivaw.ai brand asset.

## The previews

Each preview is one self-contained HTML file (~215 KB, fonts embedded). They need internet for GSAP 3.15 and Three.js 0.170 (CDN).

| File | What it is | Status |
|---|---|---|
| `Olivaw hero preview1.html` | Whole single floor in a **shaded isometric** view (glass walls with blue tops, room names on the floor, glass lift shafts). Copy left-middle, filter bar bottom-left, robot card + AI log on the right. 5 robots with stories. | Source of the **illustration style** |
| `Olivaw hero preview2.html` | **Layout we like**: app/filter bar top-left, big headline lockup bottom-left over a hairline with subhead + CTAs in a row, robot card + AI log stacked right. Its map is a zoomed-in **line-drawn ("ink")** style. | Source of the **layout + zoom** |
| `Olivaw hero preview3.html` | Exploded 3-floor building, lift moves between floors, Olivaw "O" core above sending signals. Drag to rotate. | Reference only |
| `Olivaw hero preview4.html` | Built from preview 3: one robot's story, a one-line operator panel, maker-name strip, made-up stats removed. | **Rejected**: "too many things" |
| `Olivaw hero preview5.html` | **Current direction.** Preview 2's page and zoom + preview 1's isometric engine + Chinese black. | **Chosen** |

### Preview 5 in detail (what was done, in order)

1. Page = preview 2 (CSS, markup, copy, layout). Scene = preview 1's Three.js engine (same 48 × 30 m floor plan in both, same DOM ids, so they combine cleanly).
2. In-map pins and lift labels use preview 1's soft shadowed style; backdrop uses preview 1's gradient (not preview 2's dot grid).
3. Camera = **preview 2's**: true isometric (yaw 45°, elevation 35.26°), target `(1.5, 0, -2.5)`, ~39 m of floor across the screen, view offset `(W·0.05, H·0.11)`. Click-to-focus zoom 1.35.
4. Veil = preview 2's original (designed for that zoom).
5. Nav links got preview 1's frosted pill, because the map now runs under the nav.
6. All blacks → Chinese black `#141414`, including dark scene parts (robot tops, monitors, racks, screens).
7. Robots, furniture and people scaled **~15% smaller** than preview 2's (`FS` 1.28 → 1.09, robot body 1.75 → 1.49, people 0.85) so the shaded style reads lighter; robot pins lowered to match.

Checked in a real browser at 1280×800, 1440×900, 1900×960 and 1920×1080 (earlier rounds). No layout collisions.

### How preview 4 and 5 are built

They're **generated** from the earlier previews by scripts in `tools/`, so the source previews never get hand-edited:

```bash
python3 tools/make_p5.py "Olivaw hero preview1.html" "Olivaw hero preview2.html" "Olivaw hero preview5.html"
python3 tools/make_p4.py "Olivaw hero preview3.html" "Olivaw hero preview4.html"
```

To change preview 5, edit `tools/make_p5.py` (every replacement asserts it matched exactly once) and re-run, rather than editing the 215 KB output by hand. Note: `make_p4.py` was run once and then preview 4 got two small hand tweaks (operator panel height 78px, a 1101–1399 px laptop layout), so re-running it won't reproduce those exactly.

## Running the previews

They must be served over HTTP (some browsers block `file://` module imports):

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8765/Olivaw%20hero%20preview5.html` in Chrome.
WebGL must be on: a browser with WebGL disabled stays stuck on the loader ("000 / 100").

## Decisions & feedback so far

- The three original heroes were **one idea in three layouts**; that's why we got stuck. Each tried to show the whole product at once.
- **Liked:** preview 2's layout; preview 1's isometric approach (the approach, not the exact design); preview 2's amount of zoom.
- **Disliked:** preview 4 (too much going on), preview 3's invented stats.
- Blacks must be **Chinese black**.
- Ideas raised but not applied to preview 5 (still open): a maker logo strip (the "any maker" proof), and a single hero story beat (robot → lift → door opens → "Handled by AI").

## Next steps

1. Get the client/team's read on preview 5.
2. **Problem section**: build on "Your robots work. Just rarely together." If the hero shows order (one operator), the problem section shows the chaos behind it: five apps, a robot stuck at a door, the same integration repeated per site. Ideally it reuses the same isometric floor, so hero → problem feels like one story.
3. **Loader**: already in every preview (O mark assembles, 000→100 counter, boot lines "Connecting Building A, Munich… Lift B · KONE · online…"). Make it hand off directly into the hero scene.
4. Replace placeholder content before the pitch: real maker logos (not text), and decide whether "Building A, Munich", robot IDs and the "128 handled today" counter stay as demo content.
5. Optional: neutralise the blue-grey text colours to sit with `#141414`; check tablet/mobile widths (only desktop has been tested).
