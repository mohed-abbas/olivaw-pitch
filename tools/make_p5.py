"""Preview 5 = preview 2's page (layout, panels, copy) + preview 1's isometric scene engine,
with every black switched to Chinese black."""
import sys, re

p1_path, p2_path, dst = sys.argv[1:4]
p1 = open(p1_path, encoding="utf-8").read()
p2 = open(p2_path, encoding="utf-8").read()

MOD = '<script type="module">'


def block(s, start, end):
    i = s.index(start); j = s.index(end, i)
    return s[i:j]


def importmap(s):
    return re.search(r'<script type="importmap">.*?</script>', s, re.S).group(0)


assert importmap(p1) == importmap(p2), "importmaps differ"

head = p2[: p2.index(MOD)]           # preview 2: head, CSS, body markup, logo, gsap, importmap
i = p1.index(MOD); j = p1.index("</script>", i) + len("</script>")
scene = p1[i:j]                      # preview 1: the isometric engine


def rep(s, old, new, count=1, label=""):
    n = s.count(old)
    assert n == count, f"{label or old[:60]!r}: expected {count}, found {n}"
    return s.replace(old, new)


# ------------------------------------------------------------ CSS from preview 1
# in-map pins and lift labels: preview 1's soft, shadowed style (preview 2's are ink-outlined)
head = head.replace(block(head, "/* ---------- in-map layer ---------- */", "/* ---------- preloader ---------- */"),
                    block(p1, "/* ---------- in-map layer ---------- */", "/* ---------- preloader ---------- */"))
# backdrop: preview 1's soft gradient instead of the dot grid
bg2 = re.search(r"  \.bg \{.*?\n  \.bg::after \{.*?\}\n", head, re.S).group(0)
bg1 = re.search(r"  \.bg \{.*?\}\n", p1, re.S).group(0)
head = head.replace(bg2, bg1)
# veil: keep preview 2's own veil, it was tuned for this zoom
# nav links sit over the zoomed map now: give them preview 1's frosted pill so they stay legible
head = rep(head, "  .links { display: flex; gap: 2px; }",
           "  .links { display: flex; gap: 2px; padding: 5px; border-radius: 99px; background: rgba(255,255,255,.72); border: 1px solid var(--hair); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px); }")
# the dashed robot -> card connector used by preview 1's engine
svg2 = re.search(r'<svg class="link" id="link">.*?</svg>', head, re.S).group(0)
svg1 = re.search(r'<svg class="link" id="link">.*?</svg>', p1, re.S).group(0)
head = head.replace(svg2, svg1)

# ------------------------------------------------------------ engine fitted to preview 2's layout
# camera: preview 2's zoom and angle (same 48 x 30 floor plan), applied to preview 1's engine.
# True isometric, centred near the lobby, ~39 m of floor across the screen.
scene = rep(scene, "const view = { yaw: THREE.MathUtils.degToRad(42), el: THREE.MathUtils.degToRad(36),",
            "const view = { yaw: THREE.MathUtils.degToRad(45), el: THREE.MathUtils.degToRad(35.26),")
scene = rep(scene, "fit.target = new THREE.Vector3(0, 0, 0);", "fit.target = new THREE.Vector3(1.5, 0, -2.5);")
old_fit = scene[scene.index("  // fill the screen: whole floor visible"):scene.index("  routeMat.resolution.set(W, H);")]
scene = scene.replace(old_fit, """  // preview 2's framing: how much of the floor fits across the screen, nudged up-left
  const metresAcross = 39, h = metresAcross / a / 2;
  cam.left = -a * h; cam.right = a * h; cam.top = h; cam.bottom = -h;
  cam.setViewOffset(W, H, W * 0.05, H * 0.11, W, H); cam.updateProjectionMatrix();
""")
# click-to-focus zoom: preview 2's gentler 1.35 (the base view is already close)
assert scene.count("1.45") == 3, scene.count("1.45")
scene = scene.replace("1.45", "1.35")

# objects ~15% smaller so the shaded style reads lighter at this zoom (people too, to keep proportions)
scene = rep(scene, "const FS = 1.28;", "const FS = 1.09;")
scene = rep(scene, "g.userData.body.scale.setScalar(1.75);", "g.userData.body.scale.setScalar(1.49);")
scene = rep(scene, "function person(x, z) {\n  const p = new THREE.Group(); p.position.set(x, 0, z); world.add(p);",
            "function person(x, z) {\n  const p = new THREE.Group(); p.position.set(x, 0, z); p.scale.setScalar(0.85); world.add(p);")
# robot pins follow the shorter robots down
scene = rep(scene, "toScreen(r.x, r.liftY + 2.05, r.z)", "toScreen(r.x, r.liftY + 1.8, r.z)")

# measure bounds with a clean projection (no offset left over from the previous resize)
scene = rep(scene, "cam.left = -a; cam.right = a; cam.top = 1; cam.bottom = -1; cam.zoom = 1; cam.updateProjectionMatrix();",
            "cam.left = -a; cam.right = a; cam.top = 1; cam.bottom = -1; cam.zoom = 1; cam.clearViewOffset(); cam.updateProjectionMatrix();")

# intro targets: preview 2 groups sub + CTAs in .under, and the filters live in #appbar
scene = rep(scene, '.fromTo(".sub", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.7, ease: "power3.out" }, 1.7)',
            '.fromTo(".under", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.7, ease: "power3.out" }, 1.7)')
scene = rep(scene, '\n    .fromTo(".ctas", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.7, ease: "power3.out" }, 1.8)', '')
scene = rep(scene, '.fromTo("#filters", { opacity: 0, y: 12 }', '.fromTo("#appbar", { opacity: 0, y: -10 }')

out = head + scene + "\n</body>\n</html>\n"

# ------------------------------------------------------------ Chinese black (#141414) for every black
CB = "#141414"
out = out.replace("--navy: #071426;", f"--navy: {CB};")
out = re.sub(r"#071426", CB, out)
out = re.sub(r"rgba\(\s*7,\s*20,\s*38,", "rgba(20, 20, 20,", out)
scene_blacks = {  # dark parts of the 3D scene: robot tops, monitors, racks, screens
    "0x142235": "0x141414", "0x1C2533": "0x1C1C1C", "0x2B3545": "0x262626",
    "0x18202D": "0x161616", "0x2A303A": "0x232323", "0x0b1a30": "0x141414",
}
for a, b in scene_blacks.items():
    assert a in out, a
    out = out.replace(a, b)

out = out.replace("<title>Olivaw — One operator for every robot</title>", "<title>Olivaw — One operator for every robot (preview 5)</title>")
open(dst, "w", encoding="utf-8").write(out)
print("wrote", dst, len(out))
