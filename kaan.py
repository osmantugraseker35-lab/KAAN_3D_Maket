# TUSAS KAAN - 1/72 olcekli 3D baski sergi maketi (parcali, standli)
# Calistir: blender --background --factory-startup --python kaan.py -- <cikti_klasoru>
# 1 Blender birimi = 1 mm. Olculer gercek ucaktan (metre) S = 1000/72 ile cevrilir.
# Kaynak oranlar: TUSAS brosuru (boy 20.3 m, aciklik 13.4 m, yukseklik 5 m, kanat alani 71.6 m2),
# P0 on cephe fotografi (kuyruk ~21-22 derece disa yatik, hava aliklari, 5 m on govde genisligi).
import bpy, bmesh, math, sys, os, random
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.dirname(os.path.abspath(__file__))
STL_DIR = os.path.join(OUT, "renksiz_STL"); RENK_DIR = os.path.join(OUT, "renkli_OBJ"); GLB_DIR = os.path.join(OUT, "renkli_GLB")
FONT_ADAYLARI = [r"C:\Windows\Fonts\ariblk.ttf", os.path.join(os.environ.get("LOCALAPPDATA", ""), r"Microsoft\Windows\Fonts\ariblk.ttf")]
FONT_YOLU = next((f_ for f_ in FONT_ADAYLARI if os.path.exists(f_)), None)
if FONT_YOLU is None: raise RuntimeError("Arial Black (ariblk.ttf) bulunamadi. Aranan yollar: " + " | ".join(FONT_ADAYLARI))
for _d in (STL_DIR, RENK_DIR, GLB_DIR):
    os.makedirs(_d, exist_ok=True)
    for _f in os.listdir(_d):
        if _f.lower().endswith((".stl", ".obj", ".mtl", ".glb")): os.remove(os.path.join(_d, _f))

S = 1000.0 / 72.0                 # 1 m gercek = 13.89 mm maket
def m(v): return v * S
def V(x, y, z): return Vector((x * S, y * S, z * S))
ZS = m(-0.10)                     # ust/alt govde bolme duzlemi = kanat ve yatay kuyruk alt yuzu
X_UST, X_ALT = m(8.7), m(10.0)    # ust ve alt yarinin enine bolme yerleri (kaydirmali = saglam ek; 02 parcasi 175 mm)
CL = 0.2                          # gecme boslugu (mm)
PIN_R = 1.05                      # 1.75 mm filament parcasi icin pim deligi yaricapi (FDM delikleri kucultur)
PITCH = math.radians(15)          # standda burun yukari aci
ROLL = math.radians(20)           # standda yatis (sol kanat alcakta, seyirciye dogru)
LEAN = math.radians(20)           # direk tabandan one (seyirci tarafina) egim
BASE_X, BASE_Y, BASE_T = 170.0, 90.0, 12.0   # kaide olculeri (mm)
CLEAR = 10.0                      # en alcak ucak noktasi ile kaide ustu arasi (mm)
POST_R = 4.5
FAIL = []

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0      # .blend1 olusmasin
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 0.001; sc.unit_settings.length_unit = 'MILLIMETERS'

# ---------------- malzemeler (renkler LINEAR deger) ----------------
def mat(name, rgb, metal=0.0, rough=0.5):
    mt = bpy.data.materials.new(name)
    mt.diffuse_color = (*rgb, 1); mt.metallic = metal; mt.roughness = rough
    mt.use_nodes = True
    b = mt.node_tree.nodes.get("Principled BSDF")
    if b:
        b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
    return mt
# P0 boyasi, ucus fotograflarindan goz karariyla (sicak, puslu isik dusulerek)
M_GRI = mat("Govde_acik_gri", (0.48, 0.56, 0.64), 0.1, 0.55)       # arka govde ve kanat: acik mavi-gri
M_ON = mat("Govde_orta_gri", (0.28, 0.335, 0.39), 0.1, 0.55)       # on govde ve gecis cizgileri
M_ALT_KOYU = mat("Alik_yani_koyu_gri", (0.12, 0.145, 0.175), 0.1, 0.55)
M_RADOM = mat("Radom_acik", (0.66, 0.71, 0.76), 0.1, 0.5)
M_DIKEY = mat("Dikey_kuyruk_gri", (0.17, 0.215, 0.27), 0.1, 0.55)
M_ACIK = mat("Kirli_beyaz", (0.73, 0.70, 0.63), 0.0, 0.6)            # kanopi arkasindaki zemin
M_KREM = mat("Krem_yuzey", (0.93, 0.83, 0.67), 0.0, 0.6)           # boyasiz gorunen hareketli yuzeyler
M_YESIL = mat("Yesil_astar", (0.10, 0.21, 0.165), 0.0, 0.6)        # yatay kuyruk kokundeki serit
M_ISARET = mat("Isaret_yesili", (0.01, 0.42, 0.13), 0.0, 0.5)
M_PANEL = mat("Panel_cizgisi", (0.07, 0.075, 0.085), 0.1, 0.6)
M_KANOPI = mat("Kanopi_koyu_mavi_gri", (0.025, 0.036, 0.051), 0.4, 0.12)   # #2c3540
M_SENSOR = mat("Sensor_cami", (0.025, 0.03, 0.035), 0.3, 0.12)
M_ALIK = mat("Hava_aligi_ic", (0.04, 0.042, 0.045), 0.0, 0.8)
M_NOZUL = mat("Nozul", (0.17, 0.15, 0.13), 0.85, 0.4)
M_NOZUL_IC = mat("Nozul_ic", (0.015, 0.015, 0.015), 0.3, 0.7)
M_KIRMIZI = mat("Bayrak_kirmizi", (0.77, 0.004, 0.01), 0.0, 0.5)   # #E30A17
M_BEYAZ = mat("Beyaz", (0.90, 0.90, 0.90), 0.0, 0.5)
M_YAZI = mat("Yazi_koyu", (0.008, 0.008, 0.01), 0.0, 0.5)
M_STAND = mat("Stand_siyah", (0.02, 0.02, 0.022), 0.2, 0.45)
M_STAND_YAZI = mat("Stand_yazi_beyaz", (0.95, 0.95, 0.95), 0.0, 0.5)

# ---------------- mesh yardimcilari ----------------
def link(o):
    sc.collection.objects.link(o); return o

def new_obj(name, bm, mt=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me))
    if mt: me.materials.append(mt)
    return o

def loft(name, rings, mt=None):
    """rings: kapali halka listesi (mm, Vector); tek noktali halka = sivri uc."""
    bm = bmesh.new()
    vr = [[bm.verts.new(p) for p in r] for r in rings]
    for a, b in zip(vr, vr[1:]):
        if len(a) == 1:
            for i in range(len(b)): bm.faces.new((a[0], b[i], b[(i + 1) % len(b)]))
        elif len(b) == 1:
            for i in range(len(a)): bm.faces.new((a[i], a[(i + 1) % len(a)], b[0]))
        else:
            n = len(a)
            for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if len(vr[0]) > 2: bm.faces.new(vr[0])
    if len(vr[-1]) > 2: bm.faces.new(vr[-1])
    return new_obj(name, bm, mt)

def box(name, x0, x1, y0, y1, z0, z1, mt=None):
    r0 = [Vector((x0, y0, z0)), Vector((x0, y1, z0)), Vector((x0, y1, z1)), Vector((x0, y0, z1))]
    r1 = [Vector((x1, p.y, p.z)) for p in r0]
    return loft(name, [r0, r1], mt)

def revolve_x(name, prof, cy, cz, seg=48, mt=None):
    """x ekseni boyunca (cy, cz) merkezli donel cisim; prof: (x_m, r_m)."""
    rings = []
    for x, r in prof:
        if r < 1e-9: rings.append([V(x, cy, cz)])
        else: rings.append([V(x, cy + r * math.cos(2 * math.pi * i / seg), cz + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)])
    return loft(name, rings, mt)

def cyl(name, p0, p1, r, seg=24, mt=None, r1=None, ref=None):
    """ref: halka baslangic yonu (altigenlerin ayni donuste olmasi icin)."""
    p0, p1 = Vector(p0), Vector(p1); ax = (p1 - p0).normalized()
    if ref is None: t = ax.orthogonal().normalized()
    else: t = (Vector(ref) - ax * Vector(ref).dot(ax)).normalized()
    u = ax.cross(t)
    ring = lambda c, rr: [c + rr * (math.cos(2 * math.pi * i / seg) * t + math.sin(2 * math.pi * i / seg) * u) for i in range(seg)]
    return loft(name, [ring(p0, r), ring(p1, r if r1 is None else r1)], mt)

def hexp(name, p0, p1, flats, mt=None, ref=None):
    return cyl(name, p0, p1, flats / math.sqrt(3), seg=6, mt=mt, ref=ref)

def torus_x(name, x0, x1, ri, ro, cy, cz, seg=48, mt=None):
    """x ekseni etrafinda dikdortgen kesitli halka (mm)."""
    bm = bmesh.new()
    pr = [[bm.verts.new((x, cy + r * math.cos(a), cz + r * math.sin(a))) for x, r in ((x0, ri), (x1, ri), (x1, ro), (x0, ro))]
          for a in [2 * math.pi * i / seg for i in range(seg)]]
    for i in range(seg):
        a, b = pr[i], pr[(i + 1) % seg]
        for k in range(4): bm.faces.new((a[k], a[(k + 1) % 4], b[(k + 1) % 4], b[k]))
    return new_obj(name, bm, mt)

def radial_bar(name, cy, cz, th, x0, x1, r0a, r0b, r1a, r1b, hw, mt=None):
    """x ekseni etrafinda th acisinda, yaricap araligi (ra..rb) olan ince cubuk (mm)."""
    rd = Vector((0, math.cos(th), math.sin(th))); tg = Vector((0, -math.sin(th), math.cos(th))); c = Vector((0, cy, cz))
    def ring(x, ra, rb):
        o = Vector((x, 0, 0)) + c
        return [o + rd * ra - tg * hw, o + rd * ra + tg * hw, o + rd * rb + tg * hw, o + rd * rb - tg * hw]
    return loft(name, [ring(x0, r0a, r0b), ring(x1, r1a, r1b)], mt)

def ellipsoid_x(name, c, a, b, d, nu=10, nv=20, mt=None):
    rings = [[Vector((c.x - a, c.y, c.z))]]
    for i in range(1, nu):
        t = math.pi * i / nu; s = math.sin(t)
        rings.append([Vector((c.x - a * math.cos(t), c.y + b * s * math.cos(2 * math.pi * j / nv), c.z + d * s * math.sin(2 * math.pi * j / nv))) for j in range(nv)])
    rings.append([Vector((c.x + a, c.y, c.z))])
    return loft(name, rings, mt)

def prism(name, poly, z0, z1):
    return loft(name, [[Vector((x, y, z0)) for x, y in poly], [Vector((x, y, z1)) for x, y in poly]])

def tip_clip(o, L, T, xlo, xhi, ylo, k=100.0):
    """Ucu L (on kose) -> T (arka kose) dogrusundan keser (stealth kesik uc); ylo tarafi kalir."""
    L, T = Vector(L), Vector(T); u = (T - L).normalized()
    return boolean(o, prism("kes", [(xlo, ylo), (xhi, ylo), tuple(L + u * k), tuple(L - u * k)], -30, 30), 'INTERSECT')

def copy_obj(o, name=None, M=None):
    me = o.data.copy()
    if M is not None: me.transform(M)
    return link(bpy.data.objects.new(name or o.name + "_k", me))

def mirror_y(o, name):
    c = copy_obj(o, name, Matrix.Scale(-1, 4, (0, 1, 0)))
    bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(c.data); bm.free()
    return c

def remove(*objs):
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)

def fill_holes(bm):
    """Kucuk delikleri kapatir; yeni yuzlerin yonunu komsu yuzlere uydurur (ic bosluklarin yonu bozulmasin)."""
    bad = [e for e in bm.edges if len(e.link_faces) == 1]
    if not bad: return 0, 0
    res = bmesh.ops.holes_fill(bm, edges=bad, sides=8)
    for f in res["faces"]:
        for lp in f.loops:
            other = [l for l in lp.edge.link_loops if l.face is not f]
            if other:
                if other[0].vert is lp.vert: f.normal_flip()   # ayni yonde gecen kenar = ters yuz
                break
    return len(bad), len(res["faces"])

def yaprak_sil(bm):
    """ucgenlemede olusan sirt sirta cift ucgenler (sifir hacimli yaprak) bir kenara 4 yuz baglar; ikisini de siler."""
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    cift = {}
    for f in bm.faces: cift.setdefault(tuple(sorted(tuple(v.co) for v in f.verts)), []).append(f)
    sil = [f for l in cift.values() if len(l) % 2 == 0 for f in l]
    bmesh.ops.delete(bm, geom=sil, context='FACES')

def shells(bm):
    """bagli bilesen (kabuk) sayisi."""
    seen, n = set(), 0
    for v0 in bm.verts:
        if v0 in seen: continue
        n += 1; st = [v0]; seen.add(v0)
        while st:
            v = st.pop()
            for e in v.link_edges:
                w = e.other_vert(v)
                if w not in seen: seen.add(w); st.append(w)
    return n

def clean(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    fill_holes(bm)
    bm.to_mesh(o.data); bm.free()

def bake(o):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); old = o.data; o.data = me
    if old.users == 0: bpy.data.meshes.remove(old)

def boolean(target, tool, op, drop=True, simple=False):
    md = target.modifiers.new("b", 'BOOLEAN'); md.operation = op; md.object = tool
    md.solver = 'EXACT'; md.use_self = not simple; md.use_hole_tolerant = not simple; md.material_mode = 'TRANSFER'
    bake(target); clean(target)
    if drop: remove(tool)
    return target

def join(name, objs, drop=True):
    bm = bmesh.new(); mats = []
    for o in objs:
        me = o.data.copy(); me.transform(o.matrix_world)
        imap = []
        for mt in me.materials:
            if mt not in mats: mats.append(mt)
            imap.append(mats.index(mt))
        if imap:
            for p in me.polygons: p.material_index = imap[p.material_index]
        bm.from_mesh(me); bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for mt in mats: me.materials.append(mt)
    o = link(bpy.data.objects.new(name, me))
    if drop: remove(*objs)
    return o

def bvh_of(o, M=None):
    bm = bmesh.new(); bm.from_mesh(o.data)
    if M is not None: bm.transform(M)
    t = BVHTree.FromBMesh(bm); bm.free(); return t

def vol_cg(o, M=None):
    bm = bmesh.new(); bm.from_mesh(o.data)
    if M is not None: bm.transform(M)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    vt = 0.0; c = Vector()
    for f in bm.faces:
        a, b, d = [v.co for v in f.verts]; v = a.dot(b.cross(d)) / 6.0; vt += v; c += v * (a + b + d) / 4.0
    bm.free()
    return vt, (c / vt if abs(vt) > 1e-9 else c)

def bbox(o, M=None):
    ps = [(M @ v.co) if M is not None else v.co for v in o.data.vertices]
    return Vector((min(p.x for p in ps), min(p.y for p in ps), min(p.z for p in ps))), Vector((max(p.x for p in ps), max(p.y for p in ps), max(p.z for p in ps)))

def nonmanifold(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    n = sum(1 for e in bm.edges if not e.is_manifold); bm.free(); return n

# ---------------- PCHIP (tasmayan kubik) interpolasyon ----------------
def pchip(xs, ys):
    n = len(xs); h = [xs[i + 1] - xs[i] for i in range(n - 1)]; d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    mm = [0.0] * n; mm[0] = d[0]; mm[-1] = d[-1]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] <= 0: mm[i] = 0.0
        else:
            w1 = 2 * h[i] + h[i - 1]; w2 = h[i] + 2 * h[i - 1]; mm[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    def f(x):
        if x <= xs[0]: return ys[0]
        if x >= xs[-1]: return ys[-1]
        i = 0
        while xs[i + 1] < x: i += 1
        t = (x - xs[i]) / h[i]; t2, t3 = t * t, t * t * t
        return ((2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h[i] * mm[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * h[i] * mm[i + 1])
    return f

# =====================================================================
# 1) GOVDE: kosegen (stealth) kesitli loft. Kesit: ust orta, omuz, keskin yan kenar (chine), alt yan, alt orta
# =====================================================================
#      x     zt    yts   zts   zc     ybs   zbs    zb      (metre, x burundan geriye)
ST = [(0.15, -0.02, 0.05, -0.03, -0.07, 0.05, -0.11, -0.12),
      (0.6, 0.12, 0.14, 0.08, -0.07, 0.14, -0.20, -0.24),
      (1.5, 0.34, 0.30, 0.28, -0.07, 0.30, -0.36, -0.42),
      (2.5, 0.53, 0.42, 0.45, -0.07, 0.42, -0.50, -0.57),
      (3.3, 0.66, 0.50, 0.57, -0.07, 0.50, -0.60, -0.67),
      (4.5, 0.82, 0.56, 0.74, -0.07, 0.60, -0.71, -0.78),
      (6.0, 0.93, 0.63, 0.84, -0.07, 0.70, -0.79, -0.85),
      (7.5, 1.04, 0.76, 0.90, -0.07, 0.85, -0.83, -0.89),
      (9.0, 1.00, 0.95, 0.86, -0.07, 1.20, -0.86, -0.92),
      (11.0, 0.92, 1.15, 0.78, -0.07, 1.55, -0.85, -0.92),
      (13.0, 0.85, 1.25, 0.72, -0.07, 1.60, -0.80, -0.88),
      (15.0, 0.78, 1.30, 0.66, -0.07, 1.55, -0.72, -0.80),
      (17.0, 0.68, 1.25, 0.58, -0.07, 1.40, -0.62, -0.70),
      (18.6, 0.60, 1.15, 0.52, -0.07, 1.25, -0.55, -0.60),
      (19.4, 0.55, 1.05, 0.48, -0.07, 1.10, -0.50, -0.55)]
XS = [r[0] for r in ST]
F = [pchip(XS, [r[k] for r in ST]) for k in range(1, 8)]
F.insert(3, None)
def dogrusal(noktalar):
    def f(x):
        if x <= noktalar[0][0]: return noktalar[0][1]
        for (x0, y0), (x1, y1) in zip(noktalar, noktalar[1:]):
            if x <= x1: return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return noktalar[-1][1]
    return f
# chine'in ustten gorunusu: burun yani duz, 5.2 m'de kose, alik omzu 6.3 m'de ikinci kose
YC = [(0.15, 0.07), (0.6, 0.30), (1.5, 0.62), (2.5, 0.83), (5.2, 1.10), (6.3, 2.05), (9.0, 2.15), (13.0, 2.15), (15.0, 2.10), (17.0, 2.00), (18.6, 1.85), (19.4, 1.60)]
F[3] = dogrusal(YC)
def chaikin(pts, sharp, it=2):
    """Kapali profili yumusatir; sharp=True koseler (chine) oldugu gibi kalir."""
    for _ in range(it):
        n = len(pts); out, osh = [], []
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]; sa, sb = sharp[i], sharp[(i + 1) % n]
            if not sa: out.append(a * 0.75 + b * 0.25); osh.append(False)
            out.append(b if sb else a * 0.25 + b * 0.75); osh.append(sb)
        pts, sharp = out, osh
    return pts

def sec(x):
    zt, yts, zts, yc, zc, ybs, zbs, zb = [f(x) for f in F]
    d = zts - zt
    right = [(0, zt), (yts / 3, zt + d / 9), (2 * yts / 3, zt + 4 * d / 9), (yts, zts), (yc, zc), (ybs, zbs), (ybs / 2, zb + (zbs - zb) * 0.25), (0, zb)]
    left = [(-y, z) for y, z in right[1:-1]][::-1]
    prof = [Vector(p) for p in right + left]
    sharp = [i in (4, len(right) + 2) for i in range(len(prof))]
    return [V(x, p.x, p.y) for p in chaikin(prof, sharp)]
zt_f, zb_f = F[0], F[7]
xs = [0.15, 0.3, 0.45, 0.6, 0.8] + [1.0 + 0.25 * i for i in range(74)] + [19.4]
xs = sorted(set(round(x, 4) for x in xs + [p_[0] for p_ in YC] if x <= 19.4))
fuselage = loft("govde_loft", [[V(0, 0, -0.07)]] + [sec(x) for x in xs], M_GRI)

# kanopi ve arkasindaki sirt tek loft: cam kisa ve alt kenari kose yapan cokgen, cerceveler 0.35 mm kabarik,
# arka cerceveden sonra ayni kesit govde rengi sirt olarak alcalir
CAM0, CAM1 = 3.35, 6.45
CERCEVE = [(CAM0, 3.55), (4.40, 4.60), (6.22, CAM1)]     # on uc, on cam kemeri, arka kemer
CAN_Z0, CERCEVE_D = 0.55, 0.35
can_w = dogrusal([(3.35, 0.12), (3.8, 0.42), (4.4, 0.62), (5.0, 0.68), (5.7, 0.66), (6.45, 0.50), (7.2, 0.46), (8.5, 0.40), (10.0, 0.33), (11.4, 0.20)])
can_z = pchip([3.35, 3.8, 4.4, 5.0, 5.7, 6.45, 7.2, 8.5, 10.0, 11.4], [0.76, 1.09, 1.35, 1.44, 1.42, 1.33, 1.22, 1.11, 0.99, 0.86])
can_alt = dogrusal([(3.35, 0.73), (3.9, 0.83), (5.6, 0.90), (6.45, 1.12)])     # camin alt kenari
def can_acilar(x):
    a0 = math.asin(max(0.02, min(0.95, (can_alt(x) - CAN_Z0) / (can_z(x) - CAN_Z0))))
    a1 = min(a0 + 0.16, 1.45)
    sag = [(-0.45, 0), ((a0 - 0.45) / 2, 0), (a0 - 0.004, 0), (a0, 1), (a1, 1)]
    cam = [(a1 + 0.004 + (math.pi - 2 * a1 - 0.008) * i / 20, 0) for i in range(21)]
    return sag + cam + [(math.pi - a, k) for a, k in sag[::-1]]
def can_loft():
    xs_ = [CAM0 + 0.12 * i for i in range(26)] + [3.9, 5.6, 5.0, 5.7, CAM1, 6.8, 7.2, 7.8, 8.5, 9.25, 10.0, 10.7, 11.4]
    for a, b in CERCEVE: xs_ += [a, b, a - 0.012, b + 0.012]
    xs_ = sorted(set(round(x, 3) for x in xs_ if x >= CAM0))
    kemer = [any(a - 1e-6 <= x <= b + 1e-6 for a, b in CERCEVE) for x in xs_]
    rings = []
    for x, k_ in zip(xs_, kemer):
        ring = []
        for a, kenar in can_acilar(min(x, CAM1)):
            p = V(x, can_w(x) * math.cos(a), CAN_Z0 + (can_z(x) - CAN_Z0) * math.sin(a))
            if x <= CAM1 and (kenar or (k_ and 0 < math.sin(a) and a0_(x) <= a <= math.pi - a0_(x))):
                p += Vector((0, math.cos(a), math.sin(a))) * CERCEVE_D
            ring.append(p)
        rings.append(ring)
    o = loft("kanopi", rings, M_GRI)
    o.data.materials.append(M_KANOPI)
    n = len(rings[0])
    for i in range(len(xs_) - 1):
        if xs_[i + 1] <= CAM1 and not (kemer[i] or kemer[i + 1]):
            for j in range(5, 25): o.data.polygons[i * n + j].material_index = 1
    return o
def a0_(x): return can_acilar(x)[3][0]
canopy = can_loft()

# kanopi onunde fasetli Karat IRST, burun altinda fasetli Toygun EO kapagi
def irst_ring(x, hw, h0, h1, hw2):
    z = zt_f(x)
    return [V(x, -hw, z - 0.06), V(x, hw, z - 0.06), V(x, hw, z + h0), V(x, hw2, z + h1), V(x, -hw2, z + h1), V(x, -hw, z + h0)]
irst = loft("irst", [[V(2.55, 0, zt_f(2.55) - 0.01)], irst_ring(2.72, 0.10, 0.03, 0.07, 0.06), irst_ring(2.92, 0.16, 0.07, 0.15, 0.10),
                     irst_ring(3.10, 0.19, 0.10, 0.19, 0.13), irst_ring(3.28, 0.19, 0.10, 0.19, 0.13)], M_SENSOR)
def eots_ring(x, k=1.0):
    zb = zb_f(x)
    return [V(x, -0.25 * k, zb + 0.10), V(x, -0.20 * k, zb - 0.10), V(x, -0.09 * k, zb - 0.15 * k), V(x, 0.09 * k, zb - 0.15 * k), V(x, 0.20 * k, zb - 0.10), V(x, 0.25 * k, zb + 0.10)]
eots = loft("eots", [[V(1.9, 0, zb_f(1.9) + 0.04)], eots_ring(2.25, 0.55), eots_ring(2.5), eots_ring(3.05), eots_ring(3.3, 0.7), [V(3.5, 0, zb_f(3.5) + 0.06)]], M_SENSOR)

# yan hava aliklari (P1: kanopi hizasinda, daha geride, daha buyuk; egik agiz, DSI benzeri govde sisligi)
ZI = -0.10 - 0.02 / S   # alik ust yuzu: bolme duzleminin 0.02 mm alti
X_LIP = 6.3
def x_face(z): return X_LIP + (-0.10 - z) * 0.3
INT = [None,
       (7.4, [(0.70, ZI), (2.05, ZI), (1.66, -1.00), (0.80, -1.00)]),
       (9.0, [(0.72, ZI), (2.10, ZI), (1.70, -1.00), (0.80, -1.00)]),
       (10.0, [(0.75, -0.14), (2.11, -0.14), (1.68, -1.00), (0.80, -1.00)]),
       (11.4, [(0.80, -0.14), (2.08, -0.14), (1.60, -0.95), (0.85, -0.95)]),
       (13.2, [(0.85, -0.14), (1.96, -0.14), (1.50, -0.80), (0.85, -0.85)])]
FACE = [(0.70, ZI), (2.02, ZI), (1.62, -1.00), (0.80, -1.00)]
def intake(sign):
    rings = [[V(x_face(z), sign * y, z) for y, z in FACE]]
    for x, pts in INT[1:]: rings.append([V(x, sign * y, z) for y, z in pts])
    if sign < 0: rings = [r[::-1] for r in rings]
    return loft("alik", rings, M_GRI)
def dsi(sign): return ellipsoid_x("dsi", V(7.0, sign * 0.62, -0.50), m(1.2), m(0.22), m(0.46), mt=M_GRI)
POCKET = [(0.90, -0.19), (1.86, -0.19), (1.54, -0.88), (0.98, -0.88)]
POCKET_D = 0.95    # cep derinligi (m), arka duvar yaklasik 13 mm iceride
def pocket(sign):
    r0 = [V(x_face(z) - 0.3, sign * y, z) for y, z in POCKET]
    cy_, cz_ = sum(p[0] for p in POCKET) / 4, sum(p[1] for p in POCKET) / 4
    r1 = [V(x_face(z) + POCKET_D, sign * (cy_ + (y - cy_) * 0.8), cz_ + (z - cz_) * 0.8) for y, z in POCKET]
    return loft("alik_ic", [r0, r1] if sign > 0 else [r0[::-1], r1[::-1]], M_ALIK)

# kuyruk kirisleri (yatay kuyruklarin baglandigi)
def boom(sign):
    def ring(x, y0, y1, h, c, zc=0.0):
        pts = [(y0, zc - h + c), (y0, zc + h - c), (y0 + c, zc + h), (y1 - c, zc + h), (y1, zc + h - c), (y1, zc - h + c), (y1 - c, zc - h), (y0 + c, zc - h)]
        r = [V(x, sign * y, z) for y, z in pts]
        return r if sign > 0 else r[::-1]
    return loft("kiris", [ring(15.5, 1.42, 2.0, 0.17, 0.07), ring(19.6, 1.42, 2.0, 0.17, 0.07), ring(20.2, 1.64, 2.0, 0.13, 0.03, -0.03), ring(20.7, 1.80, 2.0, 0.09, 0.01, -0.06), ring(21.3, 1.95, 2.0, 0.075, 0.005, -0.075)], M_GRI)   # ucu ustten sivri, yandan incelen kama (lule agzi 20.3 m)

# ikiz motor nozulu (F110): dis yuzde petal/yaprak cizgileri, icte kademeli delik, flameholder ve turbin hub'i
NZ_Y, NZ_Z = 0.76, -0.06
NZ_X0, NZ_X1 = 19.45, 20.3
def nz_r(x): return 0.57 + (0.52 - 0.57) * (x - NZ_X0) / (NZ_X1 - NZ_X0)
def nozzle(sign): return revolve_x("nozul", [(18.8, 0), (18.8, 0.57), (NZ_X0, 0.57), (NZ_X1, 0.52), (NZ_X1, 0)], sign * NZ_Y, NZ_Z, mt=M_NOZUL)
def nozzle_in(sign):
    return revolve_x("nozul_ic", [(19.55, 0), (19.55, 0.25), (19.80, 0.25), (19.80, 0.34), (20.02, 0.34), (20.02, 0.43), (20.7, 0.43), (20.7, 0)],
                     sign * NZ_Y, NZ_Z, mt=M_NOZUL_IC)
def nozzle_petals(sign):
    cy, cz = m(sign * NZ_Y), m(NZ_Z); out = []
    for i in range(16):
        th = 2 * math.pi * (i + 0.5) / 16        # yarim adim: hicbir oyuk bolme duzlemine yanasip ince serit birakmaz
        if sign < 0: th = math.pi - th           # sol lule sagin aynasi
        for x0, x1 in ((m(19.50), m(NZ_X1) + 1.0),) if i % 2 == 0 else ((m(19.95), m(NZ_X1) + 1.0),):
            ra = lambda x: m(nz_r(min(x / S, NZ_X1))) - GD
            out.append(radial_bar("petal", cy, cz, th, x0, x1, ra(x0), ra(x0) + 3.0, ra(x1), ra(x1) + 3.0, GW / 2, M_PANEL))
    for xr in (19.50, 19.95):
        out.append(torus_x("petal_halka", m(xr) - GW / 2, m(xr) + GW / 2, m(nz_r(xr)) - GD, m(nz_r(xr)) + 1.0, cy, cz, 48, M_PANEL))
    return out
def nozzle_core(sign):
    cy, cz = m(sign * NZ_Y), m(NZ_Z); out = [revolve_x("hub", [(19.50, 0), (19.50, 0.12), (19.88, 0.12), (20.02, 0)], sign * NZ_Y, NZ_Z, 24, M_NOZUL)]
    out.append(torus_x("flameholder", m(19.64), m(19.64) + 0.8, m(0.19), m(0.19) + 1.0, cy, cz, 36, M_NOZUL))
    for i in range(3):
        th = math.radians(90 + 120 * i)
        out.append(radial_bar("destek", cy, cz, th, m(19.60), m(19.60) + 1.6, m(0.10), m(0.27), m(0.10), m(0.27), 0.3, M_NOZUL))
    return out

# =====================================================================
# 2) KANAT / KUYRUK yuzeyleri: alt yuzu duz (baski tablasina yatar), ust yuzu koseli profil
# =====================================================================
EDGE = 0.6    # hucum/firar kenari kalinligi (mm) - 0.4 nozul icin guvenli
def foil(le, te, t, z0, pos):
    """pos(x_mm, z_mm)->Vector. Profil: alt duz, ustte %30-%62 arasi duz tepe."""
    c = te - le
    pts = [(le, z0), (te, z0), (te, z0 + EDGE), (le + 0.62 * c, z0 + t), (le + 0.30 * c, z0 + t), (le, z0 + EDGE)]
    return [pos(x, z) for x, z in pts]

# ana kanat (sag): hucum kenari 42 derece, firar kenari neredeyse duz (5 derece ileri), uc veteri 2 m
# (P0 ustten fotografi: firar kenari govdeye dik, kanat koku yatay kuyrugun hucum kenarina kadar uzanir)
T42, T5 = math.tan(math.radians(42)), math.tan(math.radians(5))
def w_le(y): return 9.5 + (y - 1.9) * T42
def w_te(y): return 16.2 - (y - 1.9) * T5
def w_t(y): return m(0.36 + (0.094 - 0.36) * (y - 1.2) / (6.7 - 1.2))
def wing_loft():
    rings = []
    for y in (1.0, 6.7):
        rings.append(foil(m(w_le(y)), m(w_te(y)), w_t(y), ZS, lambda x, z, y=y: Vector((x, m(y), z))))
    return loft("kanat_loft", rings, M_GRI)

# yatay kuyruk (sag): kok y=2.0 (kiris dis yuzu), aciklik 2.75 m
def s_le(y): return 16.6 + (y - 2.0) * math.tan(math.radians(42))
def s_te(y): return 21.2 - (y - 2.0) * math.tan(math.radians(3))
def s_t(y): return m(0.20 + (0.08 - 0.20) * (y - 1.6) / (5.0 - 1.6))
def stab_loft():
    rings = [foil(m(s_le(y)), m(s_te(y)), s_t(y), ZS, lambda x, z, y=y: Vector((x, m(y), z))) for y in (1.6, 5.0)]
    return loft("yatay_loft", rings, M_GRI)

# dikey kuyruk (sag): yerel duzlemde (x=veter, v=aciklik, w=kalinlik), dis yuzu duz
CANT = math.radians(26)
TV0 = Vector((0, m(1.45), m(0.225)))
MT = Matrix(((1, 0, 0, 0), (0, math.sin(CANT), -math.cos(CANT), TV0.y), (0, math.cos(CANT), math.sin(CANT), TV0.z), (0, 0, 0, 1)))
FIN_H = 2.65     # dikey kuyruk acikligi (m, egik duzlemde): P1 yuksekligi (5 m, takim dahil) icin
T_LE, T_TE = math.tan(math.radians(37)), math.tan(math.radians(16))
def v_le(v): return 15.7 + v * T_LE
def v_te(v): return 18.75 + v * T_TE
def v_t(v): return m(0.25 + (0.09 - 0.25) * v / FIN_H)
def fin_loft_local():
    rings = [foil(m(v_le(v)), m(v_te(v)), v_t(v), 0.0, lambda x, z, v=v: Vector((x, m(v), z))) for v in (0.0, FIN_H)]
    return loft("dikey_loft", rings, M_GRI)

Y_KOK = 2.2     # kanat kok kesimi: govde yan kenarinin (2.15) disinda, ikisi ust uste binip kirinti birakmasin
wingL0 = tip_clip(wing_loft(), (m(w_le(6.7)), m(6.7)), (m(w_te(6.25)), m(6.25)), m(5), m(25), m(0.5))
stub_r = boolean(copy_obj(wingL0, "kok_sag"), box("k", m(7), m(17), m(0.9), m(Y_KOK), ZS + 0.02, ZS + 10), 'INTERSECT')
stub_l = mirror_y(stub_r, "kok_sol")
wing_reg = boolean(copy_obj(wingL0, "kanat_bolge"), box("k", m(7), m(17), m(Y_KOK), m(8), ZS - 5, ZS + 10), 'INTERSECT')
stabL0 = tip_clip(stab_loft(), (m(s_le(5.0)), m(5.0)), (m(s_te(4.55)), m(4.55)), m(10), m(30), m(0.5))
stab_reg = boolean(copy_obj(stabL0, "yatay_bolge"), box("k", m(15), m(23), m(1.98), m(6), ZS - 5, ZS + 10), 'INTERSECT')
fin_reg = tip_clip(fin_loft_local(), (m(v_le(FIN_H)), m(FIN_H)), (m(v_te(FIN_H - 0.15)), m(FIN_H - 0.15)), m(10), m(30), m(-2)); fin_reg.data.transform(MT)
remove(wingL0, stabL0)

# ---------------- tirnaklar (parcada) ve yuvalar (govdede) ----------------
# yuvanin tavani destek istemesin diye icinde RIB kalinliginda kaburgalar kalir, tirnak bunlara denk gelen yariklarla
# parmaklara ayrilir. kaburga yerleri (yuvanin on ucundan mm) sag, sol ve parcalar arasinda bilerek farkli: ters
# cevrilmis, karsi tarafa ya da on-arka ters parca yuvaya girmez. yuvalar once kaburgasiz acilir, parcalar kesildikten
# sonra kaburgalar govdeye geri eklenir. yuva tabani bolme duzlemi (tablada basamak kalmasin; 0.01 yalniz boolean
# icin), oynama payinin tamami tavanda, o yuzden tirnak CL kadar alcak.
RIB = 1.2
def tab_and_slot(x0, x1, y0, y1, z0, z1, root, sag, sol):
    tab = box("tirnak", x0, x1, y0, y1, z0, z1 - CL, M_GRI)
    slot = box("yuva", x0 - CL, x1 + CL, y0 - CL - 0.1, y1 + 0.3, z0 - 0.01, z1 + CL, M_GRI)
    yarik, kaburga = [], []
    for yer in (sag, sol):
        a = [x0 - CL + c - RIB / 2 for c in yer]
        yarik.append(join("yariklar", [box("yarik", q - CL, q + RIB + CL, 0, root + 0.1, z0 - 1, z1 + CL, M_GRI) for q in a]))
        kaburga.append([box("kaburga", q, q + RIB, y0 - CL - 0.2, y1 + 0.4, z0 - 0.1, z1 + CL + 0.1, M_GRI) for q in a])
    return tab, slot, yarik, kaburga
# tirnak on ucu 11.2 m: daha onde govde sirti ince, tirnak yuzeyden disari cikar
wtab, wslot, wslit, wkab = tab_and_slot(m(11.2), m(14.2), m(1.45), m(Y_KOK) + 0.6, ZS, ZS + 2.2, m(Y_KOK),
                                        (7.5, 14.0, 23.5, 28.5, 35.5), (7.5, 14.0, 18.5, 23.5, 33.0))
# tirnak ucu 19.8 m: daha geride yuva ile kirisin ic yuzu arasinda cidar kalmaz
stab_tab, stab_slot, stab_slit, stab_kab = tab_and_slot(m(17.6), m(19.8), m(1.6), m(2.0) + 0.6, ZS, ZS + 1.6, m(2.0),
                                                        (8.5, 17.5, 26.5), (8.5, 17.5, 22.5))
# dikey kuyruk tirnagi: yerel kutu, dis yuze yaslanik. kalinlik yonunde iki yanda 0.2; yuva ile govde yuzeyi
# arasinda en az 0.6 mm cidar kalsin diye tirnak 17.25 m'de biter
ftab = box("tirnak", m(16.1), m(17.25), m(-0.26), m(0.35), 0.0, 1.4, M_GRI); ftab.data.transform(MT)
fslot = box("yuva", m(16.1) - CL, m(17.25) + CL, m(-0.26) - CL, m(0.35) + 0.3, -CL, 1.4 + CL, M_GRI); fslot.data.transform(MT)
KEY_SAG, KEY_SOL = (m(16.1) + c - RIB / 2 for c in (4.0, 6.2))

# =====================================================================
# 3) GOVDE BIRLESIMI
# =====================================================================
# pitot ve anten: ince cubuklar (0.8 mm cap) ve 0.6 mm bicak antenler; hepsi bolme duzleminin ustunde/altinda kalir
def blade(x, y, z, sign, ln, h, hw=0.3):
    """bicak anten: tabani (x,y,z) govdeye 1 mm gomulu, sign=+1 yukari, -1 asagi."""
    zz = lambda dz: z + sign * dz
    r0 = [Vector((x - ln / 2, y - hw, zz(-1.0))), Vector((x + ln / 2, y - hw, zz(-1.0))), Vector((x + ln / 2, y + hw, zz(-1.0))), Vector((x - ln / 2, y + hw, zz(-1.0)))]
    r1 = [Vector((x - ln / 2, y - hw, zz(0.0))), Vector((x + ln / 2, y - hw, zz(0.0))), Vector((x + ln / 2, y + hw, zz(0.0))), Vector((x - ln / 2, y + hw, zz(0.0)))]
    r2 = [Vector((x - ln / 2 + 1.2, y - hw, zz(h))), Vector((x + ln / 2 - 0.3, y - hw, zz(h))), Vector((x + ln / 2 - 0.3, y + hw, zz(h))), Vector((x - ln / 2 + 1.2, y + hw, zz(h)))]
    rs = [r0, r1, r2] if sign > 0 else [r[::-1] for r in (r0, r1, r2)]
    return loft("anten", rs, M_GRI)
def pitot(sign):
    p0 = Vector((m(1.75), sign * m(0.50), m(-0.065))); d = Vector((-math.cos(math.radians(28)), sign * math.sin(math.radians(28)), 0))
    return cyl("pitot", p0, p0 + d * 7.0, 0.4, 8, M_NOZUL)
ants = [pitot(1), pitot(-1)]
for x_, y_ in ((8.3, 0.0), (13.4, 0.0), (17.6, 0.0)): ants.append(blade(m(x_), m(y_), m(max(zt_f(x_), can_z(x_) if x_ < 11 else 0)) - 0.2, 1, 3.6, 3.0))
for x_, y_ in ((5.0, 0.0), (7.7, 0.0)): ants.append(blade(m(x_), m(y_), m(zb_f(x_)) + 0.4, -1, 3.0, 2.2))

adds = [canopy, irst, eots, intake(1), intake(-1), dsi(1), dsi(-1), boom(1), boom(-1), nozzle(1), nozzle(-1), stub_r, stub_l] + ants
if "--debug" in sys.argv:
    print("DBG govde_loft", nonmanifold(fuselage))
    for a in adds: print("DBG", a.name, nonmanifold(a))
    for a in adds:
        t = boolean(copy_obj(fuselage, "t"), copy_obj(a, "a"), 'UNION'); print("DBG union", a.name, nonmanifold(t))
        if nonmanifold(t):
            bm = bmesh.new(); bm.from_mesh(t.data)
            for e in [e for e in bm.edges if not e.is_manifold][:10]: print("   KENAR", [tuple(round(c_ / S, 3) for c_ in v.co) for v in e.verts], len(e.link_faces))
            bm.free()
        remove(t)
if "--debug0" in sys.argv: sys.exit(0)
body = boolean(fuselage, join("ekler", adds), 'UNION')
body.name = "govde"
print("GOVDE_BIRLESIM_OK", len(body.data.vertices), "acik", nonmanifold(body))

# ---------------- panel cizgileri (oyuk) ----------------
GW, GD = 0.6, 0.4     # oyuk genislik/derinlik (mm): 0.4 nozulla secilebilir, orta kalinlik
def ribbon(p0, p1, bvh, sign, width=GW, depth=GD, step=1.0, mt=M_PANEL):
    """p0->p1 (x,y mm) dogrusu boyunca yuzeyi izleyen oyuk kesici. sign=+1 ust yuzey, -1 alt yuzey."""
    p0, p1 = Vector(p0), Vector(p1); t = (p1 - p0).normalized()
    p0 = p0 - t * width / 2; p1 = p1 + t * width / 2
    n = Vector((-t.y, t.x)); L = (p1 - p0).length; k = max(2, int(L / step) + 1)
    rings = []
    for i in range(k):
        p = p0 + (p1 - p0) * (i / (k - 1)); ring = []
        hits = []
        for s in (-1, 1):
            q = p + n * s * width / 2
            h = bvh.ray_cast(Vector((q.x, q.y, sign * 2000)), Vector((0, 0, -sign)))
            if h[0] is None: return None
            hits.append((q, h[0].z))
        (qa, za), (qb, zb) = hits
        ring = [Vector((qa.x, qa.y, za + sign * 1.0)), Vector((qb.x, qb.y, zb + sign * 1.0)), Vector((qb.x, qb.y, zb - sign * depth)), Vector((qa.x, qa.y, za - sign * depth))]
        if sign < 0: ring = ring[::-1]
        rings.append(ring)
    return loft("oyuk", rings, mt)

bv = bvh_of(body)
cuts = []
def add_line(p0m, p1m, sign, bvh=bv, lst=cuts, depth=GD):
    r = ribbon((m(p0m[0]), m(p0m[1])), (m(p1m[0]), m(p1m[1])), bvh, sign, depth=depth)
    if r is None: print("UYARI oyuk iskalandi", p0m, p1m)
    else: lst.append(r)
def add_poly(pts, sign, bvh=bv, lst=cuts, depth=GD, closed=False):
    for a, b in zip(pts, pts[1:] + (pts[:1] if closed else [])): add_line(a, b, sign, bvh, lst, depth)
def add_saw(x0, y0, x1, y1, sign, pitch=0.24, amp=0.11, bvh=bv, lst=cuts):
    """testere disli kapak kenari: (x0,y0)-(x1,y1) dogrusuna dik dalgali cizgi."""
    L = math.hypot(x1 - x0, y1 - y0); n = max(2, int(L / pitch)); n += n % 2; ux, uy = (x1 - x0) / L, (y1 - y0) / L
    pts = [(x0 + ux * L * i / n - uy * amp * (i % 2), y0 + uy * L * i / n + ux * amp * (i % 2)) for i in range(n + 1)]
    add_poly(pts, sign, bvh, lst)

# ust: radom eki, kokpit arkasi ayrim cizgisi, sirt ve motor kaportasi panelleri
add_line((2.35, -0.40), (2.35, 0.40), 1)
add_line((1.2, -0.22), (1.2, 0.22), 1)
add_line((6.85, -0.80), (6.85, 0.80), 1, depth=0.45)         # kokpit arkasi ayrim cizgisi
for sy in (1, -1):
    add_line((8.00, 0.55 * sy), (12.4, 0.55 * sy), 1)
    add_line((12.8, 0.60 * sy), (18.2, 0.60 * sy), 1)
for x_ in (9.4, 12.6, 15.0, 17.3): add_line((x_, -0.55), (x_, 0.55), 1)
# alt: ic silah bolmesi kapaklari, on ve ana inis takimi kapaklari (kapali), testere disli kenarlar
BX0, BX1, BY = 12.4, 16.4, 0.70
add_poly([(BX0, -BY), (BX1, -BY), (BX1, BY), (BX0, BY)], -1, closed=True)
add_line((BX0, 0.0), (BX1, 0.0), -1)
add_saw(BX1 + 0.35, -BY, BX1 + 0.35, BY, -1)
add_line((BX1, -BY), (BX1 + 0.35, -BY), -1); add_line((BX1, BY), (BX1 + 0.35, BY), -1)
add_poly([(5.3, -0.24), (3.8, -0.24), (3.8, 0.24), (5.3, 0.24)], -1)           # on takim kapagi (arka kenari testere)
add_saw(5.3 + 0.0, -0.24, 5.3, 0.24, -1, pitch=0.16, amp=0.07)
for sy in (1, -1):
    y0_, y1_ = 0.28 * sy, 0.66 * sy
    add_poly([(10.7, y0_), (9.2, y0_), (9.2, y1_), (10.7, y1_)], -1)          # ana takim kapagi (arka kenari testere)
    add_saw(10.7, y0_, 10.7, y1_, -1, pitch=0.16, amp=0.07)

# ---------------- pim delikleri (1.75 mm filament parcasi) ----------------
pins = []
for x, y in [(3.0, 0), (5.4, 0), (8.15, 0.55), (8.15, -0.55), (11.0, 0.95), (11.0, -0.95), (14.0, 0.95), (14.0, -0.95), (17.0, 0.8), (17.0, -0.8)]:
    pins.append(cyl("pim", (m(x), m(y), ZS - 4.0), (m(x), m(y), ZS + 4.0), PIN_R, 16, M_GRI))
for y, z in [(0.35, 0.40), (-0.35, 0.40)]:
    pins.append(cyl("pim", (X_UST - 4.0, m(y), m(z)), (X_UST + 4.0, m(y), m(z)), PIN_R, 16, M_GRI))
for y, z in [(0.5, -0.5), (-0.5, -0.5)]:
    pins.append(cyl("pim", (X_ALT - 4.0, m(y), m(z)), (X_ALT + 4.0, m(y), m(z)), PIN_R, 16, M_GRI))

# ---------------- agirlik merkezi -> stand yuvasi ----------------
wing_r_est = boolean(copy_obj(wing_reg, "tah"), copy_obj(body, "b"), 'DIFFERENCE')
parts_est = [body, wing_r_est, mirror_y(wing_r_est, "tah2"), stab_reg, mirror_y(stab_reg, "tah3"), fin_reg, mirror_y(fin_reg, "tah4")]
vt, cg = 0.0, Vector()
for o in parts_est:
    v, c = vol_cg(o); vt += v; cg += v * c
cg /= vt
R_P = Matrix.Rotation(PITCH, 4, 'Y') @ Matrix.Rotation(ROLL, 4, 'X')     # once yatis, sonra burun yukari
R3 = R_P.to_3x3()
cgw = R_P @ cg
zmin = min(bbox(o, R_P)[0].z for o in parts_est)
remove(*[o for o in parts_est if o.name.startswith("tah")])
DISP = Matrix.Translation((-cgw.x, -cgw.y, BASE_T + CLEAR - zmin)) @ R_P
DISP_INV = DISP.inverted()
# direk ekseni (dunya): taban duzleminden seyirciye (-y) dogru LEAN kadar egik, agirlik merkezinden geciyor
D_W = Vector((0, -math.sin(LEAN), math.cos(LEAN)))
REF_W = Vector((1, 0, 0))                                                  # altigenlerin ortak yonu
cg_w = DISP @ cg
hit = bvh_of(body, DISP).ray_cast(cg_w - D_W * 400, D_W)
B_W = hit[0]                                                               # eksenin karinla kesistigi nokta
B_AC = DISP_INV @ B_W; S_AC = R3.inverted() @ D_W; REF_AC = R3.inverted() @ REF_W
SOCK_F, SOCK_D, PEG_F, PEG_L = 6.3, 7.5, 6.0, 7.0
sock = hexp("soket", B_AC - S_AC * 6.0, B_AC + S_AC * SOCK_D, SOCK_F, M_GRI, ref=REF_AC)
sock_top_z = max(v.co.z for v in sock.data.vertices)
print(f"AGIRLIK_MERKEZI_MM x={cg.x:.1f} y={cg.y:.1f} z={cg.z:.1f}  soket_ucu_z={sock_top_z:.2f} (bolme z={ZS:.2f}) soket_x={B_AC.x:.1f}")
if sock_top_z > ZS - 0.8: FAIL.append("soket bolme duzlemine cok yakin")
if B_AC.x < X_ALT + 6: FAIL.append("soket alt-arka parcada degil")

# ---------------- tum kesiciler ----------------
cutters = cuts + pins + nozzle_petals(1) + nozzle_petals(-1) + [sock, pocket(1), pocket(-1), nozzle_in(1), nozzle_in(-1), wslot, mirror_y(wslot, "y"), stab_slot, mirror_y(stab_slot, "y"), fslot, mirror_y(fslot, "y")]
if "--debug" in sys.argv:
    for i, c in enumerate(cutters):
        print("DBG kesici", i, c.name, nonmanifold(c), end=" ")
        t = boolean(copy_obj(body, "t"), copy_obj(c, "c"), 'DIFFERENCE'); print("->", nonmanifold(t))
        if i == 0:
            bm = bmesh.new(); bm.from_mesh(t.data)
            for e in bm.edges:
                if not e.is_manifold: print("   KENAR", [tuple(round(c_ / S, 3) for c_ in v.co) for v in e.verts], len(e.link_faces))
            bm.free()
        remove(t)
# kaburgali yuvalarla ikinci kesici takimi: parcalar kaburgasiz govdeden, govde parcalari kaburgalidan cikar
def kaburgali(slot, kab, name):
    o = copy_obj(slot, name)
    for k in kab: o = boolean(o, k, 'DIFFERENCE', simple=True)
    return o
fkab = [box("kaburga", a, a + RIB, m(-0.26) - CL - 0.1, m(0.35) + 0.35, -CL - 0.1, 1.4 + CL + 0.1, M_GRI) for a in (KEY_SAG, KEY_SOL)]
for k in fkab: k.data.transform(MT)
duz, fkab[1] = fkab[1], mirror_y(fkab[1], "kaburga_sol"); remove(duz)
kesici2 = [copy_obj(c, "iki") for c in cutters[:-6]]
for slot, kab_sag, kab_sol in ((wslot, wkab[0], wkab[1]), (stab_slot, stab_kab[0], stab_kab[1])):
    ayna = mirror_y(slot, "y")
    sol = []
    for k in kab_sol:
        sol.append(mirror_y(k, "k_sol")); remove(k)
    kesici2 += [kaburgali(slot, kab_sag, "y_sag"), kaburgali(ayna, sol, "y_sol")]; remove(ayna)
ayna = mirror_y(fslot, "y")
kesici2 += [kaburgali(fslot, fkab[:1], "y_sag"), kaburgali(ayna, fkab[1:], "y_sol")]; remove(ayna)
govde_ham = copy_obj(body, "govde_ham"); govde_ham2 = copy_obj(body, "govde_ham2")
agiz_kanat, agiz_yatay, agiz_dikey = (copy_obj(o, "agiz") for o in (wslot, stab_slot, fslot))
body = boolean(body, join("kesiciler", cutters), 'DIFFERENCE'); body.name = "govde"
print("GOVDE_KESIM_OK", len(body.data.vertices), "acik", nonmanifold(body))
for c in nozzle_core(1) + nozzle_core(-1): body = boolean(body, c, 'UNION', simple=True)
body.name = "govde"
print("GOVDE_NOZUL_ICI_OK", len(body.data.vertices), "acik", nonmanifold(body))
for sg in (1, -1):    # hava aligi cep derinligi: agizdan arka duvara (mm)
    zm = (POCKET[0][1] + POCKET[2][1]) / 2; ym = sg * (POCKET[0][0] + POCKET[1][0]) / 2
    h_ = bvh_of(body).ray_cast(V(x_face(zm) - 0.5, ym, zm), Vector((1, 0, 0)))
    depth = (h_[0].x - V(x_face(zm), ym, zm).x) if h_[0] is not None else 0.0
    print(f"ALIK_CEP_DERINLIGI sign={sg} {depth:.1f} mm")
    if depth < 3.0: FAIL.append(f"hava aligi cebi {depth:.1f} mm (<3)")
if "--debug" in sys.argv: sys.exit(0)

# ---------------- parcalar: (bolge + tirnak) - govde ----------------
def finish(reg, tab, yuva, disari, name):
    # kok yuzu govde yuzeyinde biter; yuva kutusunda yalniz tirnak kalir, yoksa agiz bosluksuz dolar
    # kesici 0.02 tasirilir: govde yuzeyi ve yuva duvariyla cakisik yuz kalirsa sonraki boolean acik kenar birakiyor
    bm = bmesh.new(); bm.from_mesh(yuva.data); bm.normal_update()
    for v in bm.verts: v.co += v.normal * 0.035
    bm.to_mesh(yuva.data); bm.free()
    ust = copy_obj(govde_ham, "h", Matrix.Translation(Vector(disari) * 0.02))
    reg = boolean(reg, boolean(yuva, ust, 'INTERSECT'), 'DIFFERENCE')
    o = boolean(reg, tab, 'UNION', simple=True)
    o = boolean(o, copy_obj(body, "b"), 'DIFFERENCE'); o.name = name
    if nonmanifold(o):
        bm = bmesh.new(); bm.from_mesh(o.data)
        for e in [e for e in bm.edges if not e.is_manifold][:10]: print("   FKENAR", [tuple(round(c_ / S, 3) for c_ in v.co) for v in e.verts], len(e.link_faces))
        bm.free()
    return o
wing_r = finish(wing_reg, wtab, agiz_kanat, (0, 1, 0), "kanat_sag")
stab_r = finish(stab_reg, stab_tab, agiz_yatay, (0, 1, 0), "yatay_sag")
fin_r = finish(fin_reg, ftab, agiz_dikey, MT.to_3x3() @ Vector((0, 1, 0)), "dikey_sag")
# yatay kuyruk ust yuzu: pivot ekseni ve kok boslugu (stabilize mentese cizgisi)
bs = bvh_of(stab_r); sl = []
def spiv(y): return s_le(y) + 0.45 * (s_te(y) - s_le(y))
add_line((spiv(2.4), 2.4), (spiv(4.5), 4.5), 1, bs, sl, 0.5)
add_line((s_le(2.35) + 0.5, 2.35), (s_te(2.35) - 0.35, 2.35), 1, bs, sl, 0.35)
stab_r = boolean(stab_r, join("sl", sl), 'DIFFERENCE'); stab_r.name = "yatay_sag"
# kanat ust yuzu: flaperon / kanatcik / hucum kenari flap cizgileri
bw = bvh_of(wing_r); wc = []
def tep(y, off): return (w_te(y) - off, y)
def lep(y, off): return (w_le(y) + off, y)
HD = 0.5      # mentese cizgisi derinligi (mm)
add_line(tep(2.3, 0.85), tep(4.3, 0.85), 1, bw, wc, HD); add_line(tep(4.3, 0.7), tep(6.1, 0.7), 1, bw, wc, HD)
UD = 0.3      # uc cizgisi derinligi: firar/hucum kenarina yakin, altinda en az 0.5 mm kalsin
add_line(tep(2.3, 0.85), (w_te(2.3) - 0.25, 2.3), 1, bw, wc, UD); add_line(tep(4.3, 0.85), (w_te(4.3) - 0.25, 4.3), 1, bw, wc, UD)
add_line(tep(6.1, 0.7), (w_te(6.1) - 0.25, 6.1), 1, bw, wc, UD)
add_line(lep(2.4, 0.55), lep(6.2, 0.55), 1, bw, wc); add_line(lep(6.2, 0.55), (w_le(6.2) + 0.25, 6.2), 1, bw, wc, UD)
add_line(lep(2.4, 0.55), (w_le(2.4) + 0.25, 2.4), 1, bw, wc, UD)
wing_r = boolean(wing_r, join("wc", wc), 'DIFFERENCE'); wing_r.name = "kanat_sag"
if "--debug2" in sys.argv:
    bm = bmesh.new(); bm.from_mesh(wing_r.data)
    for e in [e for e in bm.edges if not e.is_manifold]: print("   KKENAR", [tuple(round(c_ / S, 4) for c_ in v.co) for v in e.verts], len(e.link_faces), e.calc_length())
    bm.free()
# dikey kuyruk dis yuzu: dumen cizgisi (yerel duz yuzde)
MT_INV = MT.inverted()
def flat_line(p0, p1, d=GD):
    p0, p1 = Vector(p0), Vector(p1); t = (p1 - p0).normalized(); p0 -= t * GW / 2; p1 += t * GW / 2; n = Vector((-t.y, t.x)) * GW / 2
    q = [p0 - n, p0 + n, p1 + n, p1 - n]
    o = loft("oyuk", [[Vector((a.x, a.y, -1.0)) for a in q], [Vector((a.x, a.y, d)) for a in q]], M_PANEL)
    o.data.transform(MT); return o
def hinge(v): return (m(v_le(v) + 0.70 * (v_te(v) - v_le(v))), m(v))
fc = [flat_line(hinge(0.55), hinge(FIN_H - 0.55)), flat_line(hinge(FIN_H - 0.55), (m(v_te(FIN_H - 0.55)) - m(0.35), m(FIN_H - 0.55)), 0.3),
      flat_line(hinge(0.55), (m(v_te(0.55)) - m(0.35), m(0.55)), 0.3)]
fin_r = boolean(fin_r, join("fc", fc), 'DIFFERENCE')
def anahtarla(o, a, name):
    """tirnakta, govde yuzeyini CL payla izleyen kaburga yarigi."""
    k = box("yarik", a - CL, a + RIB + CL, m(-0.26) - 2, m(0.35) + 2, -1.0, 2.6, M_GRI); k.data.transform(MT)
    ust = copy_obj(govde_ham, "ust", Matrix.Translation(MT.to_3x3() @ Vector((0, CL, 0))))
    o = boolean(o, boolean(k, ust, 'INTERSECT'), 'DIFFERENCE'); o.name = name
    bm = bmesh.new(); bm.from_mesh(o.data)      # firar kenari kokunde kalan kil gibi ucgen
    bmesh.ops.dissolve_degenerate(bm, dist=0.005, edges=bm.edges[:]); bm.to_mesh(o.data); bm.free()
    if nonmanifold(o): FAIL.append(f"{name}: acik kenar")
    return o
fin_l_yerel = anahtarla(copy_obj(fin_r, "dikey_sol_yerel"), KEY_SOL, "dikey_sol_yerel")   # sag tarafta duran sol parca
fin_r = anahtarla(fin_r, KEY_SAG, "dikey_sag")
remove(govde_ham, body)
body = boolean(govde_ham2, join("kesiciler2", kesici2), 'DIFFERENCE')
for c in nozzle_core(1) + nozzle_core(-1): body = boolean(body, c, 'UNION', simple=True)
body.name = "govde"
wing_l_yerel = boolean(copy_obj(wing_r, "kanat_sol_yerel"), wslit[1], 'DIFFERENCE')
wing_r = boolean(wing_r, wslit[0], 'DIFFERENCE'); wing_r.name = "kanat_sag"
stab_l_yerel = boolean(copy_obj(stab_r, "yatay_sol_yerel"), stab_slit[1], 'DIFFERENCE')
stab_r = boolean(stab_r, stab_slit[0], 'DIFFERENCE'); stab_r.name = "yatay_sag"
wing_l = mirror_y(wing_l_yerel, "kanat_sol"); stab_l = mirror_y(stab_l_yerel, "yatay_sol"); fin_l = mirror_y(fin_l_yerel, "dikey_sol")
remove(wing_l_yerel, stab_l_yerel)

# ---------------- govdeyi 4 parcaya bol ----------------
BIG = 400
def piece(name, x0, x1, z0, z1):
    return boolean(copy_obj(body, name), box("k", x0, x1, -BIG, BIG, z0, z1), 'INTERSECT', simple=True)
print("BOLME_ONCESI acik", nonmanifold(body))
uf = piece("govde_ust_on", -BIG, X_UST, ZS, BIG); ur = piece("govde_ust_arka", X_UST, BIG, ZS, BIG)
lf = piece("govde_alt_on", -BIG, X_ALT, -BIG, ZS); lr = piece("govde_alt_arka", X_ALT, BIG, -BIG, ZS)
for o, n in ((uf, "govde_ust_on"), (ur, "govde_ust_arka"), (lf, "govde_alt_on"), (lr, "govde_alt_arka")):
    o.name = n; print("PARCA", n, "acik", nonmanifold(o), "hacim", round(vol_cg(o)[0] / 1000, 2))
    if "--debug2" in sys.argv:
        bm = bmesh.new(); bm.from_mesh(o.data)
        for e in [e for e in bm.edges if not e.is_manifold][:12]: print("   KENAR", [tuple(round(c_ / S, 3) for c_ in v.co) for v in e.verts], len(e.link_faces))
        bm.free()
if "--debug2" in sys.argv: sys.exit(0)
remove(body)

# =====================================================================
# 4) ISARETLER (sadece renkli OBJ/GLB/render): bayrak, KAAN yazisi
# =====================================================================
FONT = bpy.data.fonts.load(FONT_YOLU)   # Arial Black (yol script basinda dogrulanir)

def text_bm(txt, height):
    cu = bpy.data.curves.new("t", 'FONT'); cu.body = txt; cu.size = 1.0; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = 1.05
    cu.font = FONT
    o = link(bpy.data.objects.new("t", cu)); dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); remove(o)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    ys = [v.co.y for v in bm.verts]; xs_ = [v.co.x for v in bm.verts]; s = height / (max(ys) - min(ys))
    cx, cy = (max(xs_) + min(xs_)) / 2, (max(ys) + min(ys)) / 2
    for v in bm.verts: v.co = Vector(((v.co.x - cx) * s, (v.co.y - cy) * s, 0))
    return bm

def kaan_bm(h):
    """KAAN yazisi: duz geometrik harfler, A'lar yatay cizgisiz."""
    t = 0.27 * h; K, A, N = 0.78 * h, 0.94 * h, 0.82 * h; ara = 0.11 * h
    k = [[(0, 0), (t, 0), (t, h), (0, h)],
         [(t, 0.36 * h), (t, 0.64 * h), (K - 1.25 * t, h), (K, h)],
         [(t, 0.64 * h), (K, 0), (K - 1.25 * t, 0), (t, 0.36 * h)]]
    a = [[(0, 0), (1.12 * t, 0), (A / 2, h - 1.55 * t), (A - 1.12 * t, 0), (A, 0), (A / 2 + 0.55 * t, h), (A / 2 - 0.55 * t, h)]]
    n = [[(0, 0), (t, 0), (t, h), (0, h)], [(N - t, 0), (N, 0), (N, h), (N - t, h)],
         [(t, h), (t, h - 1.45 * t), (N - t, 0), (N - t, 1.45 * t)]]
    polys, x = [], 0.0
    for harf, en in ((k, K), (a, A), (a, A), (n, N)):
        polys += [[(x + u, v) for u, v in p] for p in harf]; x += en + ara
    return poly_bm([[(u - (x - ara) / 2, v - h / 2) for u, v in p] for p in polys])

def poly_bm(polys):
    """Icbukey cokgenleri dogru ucgenler (hilal/yildiz icin tessellate_polygon)."""
    from mathutils.geometry import tessellate_polygon
    bm = bmesh.new()
    for p in polys:
        vs = [bm.verts.new((x, y, 0)) for x, y in p]
        for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in p]]): bm.faces.new([vs[i] for i in t])
    return bm

DECAL_ISKA = 0
def place_decal(name, bm, origin, U, Vv, ray, bvh, off, mt, subdiv=True):
    """2B mesh'i (u,v) duzleminden ray yonunde yuzeye izdusurur, off mm disari kaldirir."""
    global DECAL_ISKA
    if subdiv: bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=2, use_grid_fill=True)
    ray = Vector(ray).normalized()
    for v in bm.verts:
        p = origin + v.co.x * Vector(U) + v.co.y * Vector(Vv)
        h = bvh.ray_cast(p - ray * 600, ray, 2000)
        if h[0] is None: DECAL_ISKA += 1
        v.co = (h[0] - ray * off) if h[0] is not None else p
    for f in bm.faces:
        f.normal_update()
        if f.normal.dot(-ray) < 0: f.normal_flip()
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); me.materials.append(mt); return o

def flag_polys(G):
    """Turk bayragi (G = yukseklik), gonder tarafi u=0. Kirmizi zemin + beyaz ay-yildiz."""
    c1 = (0.5 * G, 0.5 * G); r1 = 0.25 * G; c2 = (c1[0] + 0.0625 * G, c1[1]); r2 = 0.2 * G
    d = c2[0] - c1[0]; xi = (d * d + r1 * r1 - r2 * r2) / (2 * d); yi = math.sqrt(r1 * r1 - xi * xi)   # iki dairenin kesisimi
    a1 = math.atan2(yi, xi); b1 = math.atan2(yi, xi - d)
    N = 72
    outer = [(c1[0] + r1 * math.cos(a1 + (2 * math.pi - 2 * a1) * i / N), c1[1] + r1 * math.sin(a1 + (2 * math.pi - 2 * a1) * i / N)) for i in range(N + 1)]
    inner = [(c2[0] + r2 * math.cos(-b1 + (2 * b1 - 2 * math.pi) * i / N), c2[1] + r2 * math.sin(-b1 + (2 * b1 - 2 * math.pi) * i / N)) for i in range(1, N)]
    cres = outer + inner
    sc_ = ((0.5625 - 0.2 + 1 / 3 + 0.125) * G, c1[1]); R = 0.125 * G   # resmi olcu: ic daire ile yildiz dairesi arasi G/3
    star = [(sc_[0] + (R if i % 2 == 0 else R * 0.382) * math.cos(math.pi + i * math.pi / 5), sc_[1] + (R if i % 2 == 0 else R * 0.382) * math.sin(math.pi + i * math.pi / 5)) for i in range(10)]
    return [[(0, 0), (1.5 * G, 0), (1.5 * G, G), (0, G)]], [cres, star]

decals = {}
# bayrak: dikey kuyruk dis (duz) yuzu, gonder burna dogru
G = 4.0; fo = Vector((m(18.15) - 0.75 * G, m(2.12) - G / 2, 0))   # 6 x 4 mm, ucun altinda
bf = bvh_of(fin_r)
def fin_frame(local_xy):
    return MT @ Vector((local_xy[0], local_xy[1], 0))
o_w = fin_frame((fo.x, fo.y)); U_w = (MT.to_3x3() @ Vector((1, 0, 0))); V_w = (MT.to_3x3() @ Vector((0, 1, 0))); ray_w = MT.to_3x3() @ Vector((0, 0, 1))
red, white = flag_polys(G)
fl_r = place_decal("bayrak_kirmizi_sag", poly_bm(red), o_w, U_w, V_w, ray_w, bf, 0.06, M_KIRMIZI, False)
fl_w = place_decal("bayrak_beyaz_sag", poly_bm(white), o_w, U_w, V_w, ray_w, bf, 0.12, M_BEYAZ, False)
decals["dikey_sag"] = [fl_r, fl_w]
decals["dikey_sol"] = [mirror_y(fl_r, "bayrak_kirmizi_sol"), mirror_y(fl_w, "bayrak_beyaz_sol")]
# bayragin altindaki yesil-beyaz ucus testi isareti
ix, iv = m(18.15) + 0.6, m(2.12) - G / 2 - 2.8
def isaret(name, noktalar, off, mt):
    return place_decal(name, poly_bm([[(x - fo.x, y - fo.y) for x, y in noktalar]]), o_w, U_w, V_w, ray_w, bf, off, mt, False)
ye = isaret("isaret_yesil_sag", [(ix - 2.3, iv - 1.7), (ix + 1.0, iv - 1.7), (ix + 2.3, iv + 1.7), (ix - 1.0, iv + 1.7)], 0.06, M_ISARET)
be = isaret("isaret_beyaz_sag", [(ix - 0.9, iv - 1.2), (ix - 0.15, iv - 1.2), (ix + 0.9, iv + 1.2), (ix + 0.15, iv + 1.2)], 0.12, M_BEYAZ)
decals["dikey_sag"] += [ye, be]
decals["dikey_sol"] += [mirror_y(ye, "isaret_yesil_sol"), mirror_y(be, "isaret_beyaz_sol")]
bu = bvh_of(uf); kd = []
for s_ in (1, -1):   # KAAN yazisi: kanopinin hemen arkasinda, ust yan egimli yuzde (harf yuksekligi 7 mm)
    nrm = Vector((0, 0.57 * s_, 0.82))
    org = V(7.44, s_ * 0.90, 0.8) + nrm * m(1.0)
    c8, s8 = math.cos(math.radians(8)), math.sin(math.radians(8))   # satir one dogru orta eksene yaklasir
    yazi = kaan_bm(8.5)
    bmesh.ops.subdivide_edges(yazi, edges=yazi.edges[:], cuts=4, use_grid_fill=True)
    kd.append(place_decal("kaan_yazi_" + ("sag" if s_ > 0 else "sol"), yazi, org, (-s_ * c8, -s8, 0), (0.115, -0.82 * s_, 0.57), -nrm, bu, 0.16, M_YAZI))
decals["govde_ust_on"] = kd
print("DECAL_ISKA", DECAL_ISKA)
if DECAL_ISKA: FAIL.append(f"decal isini {DECAL_ISKA} noktada yuzeyi iskaladi")

# =====================================================================
# 5) SERGI STANDI: dikdortgen kaide + one egik direk + altigen kilit (ucak 15 derece burun yukari, 20 derece yatis)
# =====================================================================
base = box("kaide", -BASE_X / 2, BASE_X / 2, -BASE_Y / 2, BASE_Y / 2, 0.0, BASE_T, M_STAND)
t_f = lambda z: (z - B_W.z) / D_W.z
F_BASE = B_W + D_W * t_f(BASE_T)                                 # eksenin kaide ustunu deldigi nokta
post_top = B_W - D_W * 2.5
# etegin egik alt kapagi kaidenin icinde kalir (yaricap ayni koniklikle uzatildi)
parts_st = [cyl("direk_etek", B_W + D_W * t_f(BASE_T - 3.5), B_W + D_W * t_f(BASE_T + 4.5), POST_R + 4.8, 48, M_STAND, r1=POST_R),
            cyl("direk", B_W + D_W * t_f(BASE_T - 0.5), post_top, POST_R, 48, M_STAND),
            hexp("pim6", post_top - D_W * 0.5, B_W + D_W * PEG_L, PEG_F, M_STAND, ref=REF_W)]

def relief_front(bm, x0, z0, thick=0.6):
    """z=0 duzlemindeki 2B mesh'i kaidenin on (-y) yuzune thick mm kabartma olarak koyar; (x0, z0): yuz uzerindeki yer."""
    ext = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
    for v in bm.verts: v.co.z = -0.3
    for v in [g for g in ext["geom"] if isinstance(g, bmesh.types.BMVert)]: v.co.z = thick
    for v in bm.verts: v.co = Vector((x0 + v.co.x, -BASE_Y / 2 - v.co.z, z0 + v.co.y))
    return bm
GL = 8.0                                   # harf yuksekligi (mm)
tb = text_bm("KAAN", GL)
tw = max(v.co.x for v in tb.verts) - min(v.co.x for v in tb.verts)
GF = 18.0                                  # ay-yildiz cercevesi (bayrak yuksekligi G); hilal capi 0.5*G = 9 mm
_, cs_polys = flag_polys(GF)
cs_w = 0.9458 * GF - 0.25 * GF; GAP = 6.0
x_start = -(cs_w + GAP + tw) / 2
cs = poly_bm([[(x - 0.25 * GF + x_start, y - 0.5 * GF) for x, y in p] for p in cs_polys])
tmin = min(v.co.x for v in tb.verts)
for v in tb.verts: v.co.x += x_start + cs_w + GAP - tmin
parts_st.append(new_obj("kaide_ay_yildiz", relief_front(cs, 0.0, BASE_T / 2), M_STAND_YAZI))
parts_st.append(new_obj("kaide_yazi", relief_front(tb, 0.0, BASE_T / 2), M_STAND_YAZI))
def ots_bm():
    """2 mm'lik "OTS": 0,4 mm cubuk harfler; bu boyda yazi tipinin S agzi kapaniyor."""
    bm = bmesh.new(); vs = {}
    harfler = (("###", "#.#", "#.#", "#.#", "###"), ("###", ".#.", ".#.", ".#.", ".#."), ("###", "#..", "###", "..#", "###"))
    for i, satirlar in enumerate(harfler):
        xs = (0.0, 0.5, 0.9, 1.4) if i == 1 else (0.0, 0.4, 1.0, 1.4)
        for r, satir in enumerate(satirlar):
            for c, h in enumerate(satir):
                if h != "#": continue
                x0, x1, y0, y1 = 1.8 * i + xs[c], 1.8 * i + xs[c + 1], 0.4 * (4 - r), 0.4 * (5 - r)
                kose = [(round(x, 3), round(y, 3)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
                for k in kose:
                    if k not in vs: vs[k] = bm.verts.new((*k, 0))
                bm.faces.new([vs[k] for k in kose])
    return bm
parts_st.append(new_obj("kaide_ots", relief_front(ots_bm(), BASE_X / 2 - 2.5 - 5.0, 1.5, thick=0.4), M_STAND_YAZI))
PEG_PTS = [v.co.copy() for v in parts_st[2].data.vertices]
stand = boolean(base, join("st", parts_st), 'UNION'); stand.name = "stand"

# =====================================================================
# 6) OTOMATIK KONTROLLER
# =====================================================================
PARTS = [("01_govde_ust_on", uf), ("02_govde_ust_arka", ur), ("03_govde_alt_on", lf), ("04_govde_alt_arka", lr),
         ("05_kanat_sag", wing_r), ("06_kanat_sol", wing_l), ("07_dikey_kuyruk_sag", fin_r), ("08_dikey_kuyruk_sol", fin_l),
         ("09_yatay_kuyruk_sag", stab_r), ("10_yatay_kuyruk_sol", stab_l)]
def smooth(o, ang=35.0):
    """Renk/GLB gorunumu icin: yuzler yumusak, aci > ang olan kenarlar (chine, kapak) keskin kalir. Geometriyi degistirmez."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    for f in bm.faces: f.smooth = True
    for e in bm.edges: e.smooth = not (len(e.link_faces) == 2 and e.calc_face_angle(0.0) > math.radians(ang))
    bm.to_mesh(o.data); bm.free()
for n_, o_ in PARTS + [("stand", stand)]: smooth(o_, 25.0 if ("govde" in n_ or n_ == "stand") else 3.0)
stand_plane = copy_obj(stand, "stand_ucak_koord", DISP_INV)
CHECK = PARTS + [("11_stand", stand_plane)]
def shrunk(o, d=0.05):
    c = copy_obj(o, "kucuk")
    for v in c.data.vertices: v.co -= v.normal * d
    return c
print("---- KONTROL: cakisma ----")
for i in range(len(CHECK)):
    for j in range(i + 1, len(CHECK)):
        (na, a), (nb, b) = CHECK[i], CHECK[j]
        a0, a1 = bbox(a); b0, b1 = bbox(b)
        if any(a1[k] < b0[k] - 0.01 or b1[k] < a0[k] - 0.01 for k in range(3)): continue
        t = boolean(copy_obj(a, "ia"), copy_obj(b, "ib"), 'INTERSECT', simple=True)
        v = abs(vol_cg(t)[0]) if len(t.data.polygons) else 0.0
        remove(t)
        if v > 5.0:   # yuz yuze temasta exact boolean yanilabiliyor: 0.05 mm icerden tekrar olc
            t = boolean(shrunk(a), shrunk(b), 'INTERSECT', simple=True)
            v = min(v, abs(vol_cg(t)[0]) if len(t.data.polygons) else 0.0); remove(t)
        flag = "HATA" if v > 5.0 else "ok"
        print(f"  {na} x {nb}: kesisim hacmi {v:.3f} mm3 {flag}")
        if v > 5.0: FAIL.append(f"cakisma {na} x {nb} ({v:.2f} mm3)")
remove(stand_plane)
if "--debug3" in sys.argv:
    for fb in (fin_r, fin_l):
        t = boolean(copy_obj(ur, "ia"), copy_obj(fb, "ib"), 'INTERSECT'); v1 = vol_cg(t)[0] if len(t.data.polygons) else 0; remove(t)
        u = boolean(copy_obj(ur, "ua"), copy_obj(fb, "ub"), 'UNION', simple=True); v2 = vol_cg(ur)[0] + vol_cg(fb)[0] - vol_cg(u)[0]
        print("DBG3", fb.name, "kesisim(tolerans)", round(v1, 3), "birlesim farki", round(v2, 3), "acik", nonmanifold(u))
        remove(u)
    sys.exit(0)
# denge: ucak + stand agirlik merkezi taban elipsinin icinde mi
vt, cgt = 0.0, Vector()
for n, o in PARTS:
    v, c = vol_cg(o, DISP); vt += v; cgt += v * c
vs, cs = vol_cg(stand); vt_all = vt + vs; cg_all = (cgt + vs * cs) / vt_all
margin = min(BASE_X / 2 - abs(cg_all.x), BASE_Y / 2 - abs(cg_all.y))
print(f"DENGE: toplam agirlik merkezi x={cg_all.x:.2f} y={cg_all.y:.2f} z={cg_all.z:.1f} mm, kaide kenarina min {margin:.1f} mm (kaide {BASE_X:.0f}x{BASE_Y:.0f})")
if margin < 10.0: FAIL.append(f"denge: toplam agirlik merkezi kaide kenarina {margin:.1f} mm (>= 10 olmali)")
pm = min(BASE_X / 2 - abs(F_BASE.x), BASE_Y / 2 - abs(F_BASE.y))
print(f"DIREK_TABANI: F_BASE x={F_BASE.x:.1f} y={F_BASE.y:.1f}, kaide kenarina {pm:.1f} mm (>= {POST_R + 3:.1f} olmali)")
if pm < POST_R + 3: FAIL.append(f"direk tabani kaide kenarina {pm:.1f} mm (>= {POST_R + 3:.1f} olmali)")
xd, yd = R3 @ Vector((1, 0, 0)), R3 @ Vector((0, 1, 0))
print(f"STAND_ACILARI: burun_yukari={math.degrees(math.asin(-xd.z)):.1f} kanat_egimi={math.degrees(math.asin(yd.z)):.1f} direk_egimi={math.degrees(math.acos(D_W.z)):.1f} (one/seyirciye) direk_capi={2 * POST_R:.1f} mm")
# pim sokete tam oturuyor mu: pim kosesi ile altigen yuva arasindaki en kucuk bosluk
def hex_gap(p, c, ax, ref, flats):
    q = p - c; q -= ax * q.dot(ax); t = (ref - ax * ref.dot(ax)).normalized(); u = ax.cross(t)
    return flats / 2 - max(abs(q.dot(t * math.cos(math.radians(30 + 60 * k)) + u * math.sin(math.radians(30 + 60 * k)))) for k in range(3))
gaps = [hex_gap(DISP_INV @ p, B_AC, S_AC, REF_AC, SOCK_F) for p in PEG_PTS]
ax_ = [(DISP_INV @ p - B_AC).dot(S_AC) for p in PEG_PTS]
print(f"PIM_SOKET: yan bosluk min {min(gaps):.2f} mm, pim ucu soket icinde {max(ax_):.1f}/{SOCK_D} mm")
if not (0.05 <= min(gaps) <= 0.4) or max(ax_) > SOCK_D - 0.2: FAIL.append("pim sokete oturmuyor")
# toplam olculer
amin = Vector((1e9,) * 3); amax = Vector((-1e9,) * 3)
for n, o in PARTS:
    a0, a1 = bbox(o); amin = Vector(map(min, amin, a0)); amax = Vector(map(max, amax, a1))
dims = amax - amin
print(f"MAKET_OLCULERI_MM boy={dims.x:.1f} aciklik={dims.y:.1f} yukseklik(teker yok)={dims.z:.1f}  (gercek/72: 281.9 x 186.1)")

# ---------------- boya (yalniz renkli dosyalar): P0 duzeni ----------------
SERIT = 0.07                      # m, gecis cizgilerinin eni (maketde 1 mm); cizgiler bir atlayarak
def gecis_dizileri():
    """y seridi basina: orta gri zeminin bittigi x ve acik ince cizgilerin x araliklari (m)."""
    rnd = random.Random(7); d = {}
    for j in range(-32, 32):
        zemin = rnd.uniform(10.6, 12.6); ar = []
        x = rnd.uniform(8.6, 9.6)
        while j % 2 == 0 and abs(j) > 4 and x < 13.4:
            boy = rnd.uniform(0.7, 1.7) * (1.0 - 0.4 * max(0.0, x - 11.0) / 2.4)
            ar.append((x, x + boy)); x += boy + rnd.uniform(0.1, 0.28) + 0.3 * max(0.0, x - 11.5)
        d[j] = (zemin, ar)
    return d
DIZI = gecis_dizileri()
# kanat koku ustundeki kucuk krem dikdortgenler (merkez x, |y|)
KAPAK = ((12.08, 1.55), (12.68, 1.50), (13.83, 1.62), (12.10, 2.24), (12.72, 2.25), (13.42, 2.30), (13.90, 2.24))
def kapak_mi(c):
    return any(abs(c.x - x) < 0.18 and abs(abs(c.y) - y) < 0.07 for x, y in KAPAK)
def yama_mi(c):
    """kanopi arkasindaki kirli beyaz zemin: one dogru ucu sivri."""
    y = abs(c.y)
    return y < 0.84 and 7.15 + 1.35 * y < c.x < 9.65 - 0.3 * y
def burun_yani(c, n):
    """radomun arkasinda, burnun alt yanindaki koyu yamuk."""
    ust = 0.06 + 0.14 * (c.x - 2.2)
    return radom_siniri(c.y, c.z) < c.x < 3.35 and c.z < ust and abs(c.y) > 0.16
def radom_siniri(y, z):
    t = (math.atan2(z + 0.07, y) * 8 / math.pi) % 1.0
    return 2.20 + 0.45 * abs(2 * t - 1)
def boya(o, ad, P=None):
    """o'nun govde rengi (M_GRI) yuzlerini P0 duzenine gore ayirir.
    ad: parca adi; P: ucak ekseninden o'nun koordinatlarina donusum (sol dikey kuyruk yerelde aynali)."""
    govde, dikey = ad.startswith("govde"), ad.startswith("dikey")
    if not (govde or dikey or ad.startswith("kanat") or ad.startswith("yatay")): return
    bm = bmesh.new(); bm.from_mesh(o.data)
    if P is not None: bm.transform(P.inverted())
    if dikey: bm.transform(MT_INV)                 # x veter, y aciklik, z kalinlik (mm)
    def dilim(i, deger, sec):
        fs = [f for f in bm.faces if sec(f)]
        if not fs: return
        geom = fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts})
        no = Vector((0, 0, 0)); no[i] = 1
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=no * deger, plane_no=no, dist=1e-4)
    def egik(nokta, no, sec=lambda c: True):
        fs = [f for f in bm.faces if sec(f.calc_center_median())]
        if not fs: return
        geom = fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts})
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=nokta, plane_no=Vector(no).normalized(), dist=1e-4)
    def arasi(i, alt, ust):
        return lambda f: min(v.co[i] for v in f.verts) < m(ust) and max(v.co[i] for v in f.verts) > m(alt)
    def yuva(mt):
        adlar = [x.name for x in o.data.materials]
        if mt.name not in adlar: o.data.materials.append(mt); adlar.append(mt.name)
        return adlar.index(mt.name)
    gri = [i for i, mt in enumerate(o.data.materials) if mt == M_GRI]
    def uygula(secim):
        bm.normal_update()
        for f in bm.faces:
            if f.material_index not in gri: continue
            mt = secim(f.calc_center_median() / S, f.normal)
            if mt: f.material_index = yuva(mt)

    def burun_kes():
        on = arasi(0, 2.1, 3.5)
        egik(Vector((m(2.2), 0, m(0.06))), (-0.14, 0, 1), lambda c: 2.0 < c.x / S < 3.6)
        dilim(0, m(3.35), on)
        for y_ in (-0.16, 0.16): dilim(1, m(y_), on)
    def kapak_kes():
        for x, y in KAPAK:
            for sy in (1, -1):
                for i, d_, w in ((0, x, 0.18), (1, sy * y, 0.07)):
                    for e_ in (-w, w):
                        yakin = lambda f, a=arasi(0, x - 0.18, x + 0.18), b=arasi(1, sy * y - 0.07, sy * y + 0.07): a(f) and b(f)
                        dilim(i, m(d_ + e_), yakin)
    if govde and "ust" in ad:
        burun_kes(); kapak_kes()
        for y_ in (-0.84, 0.84): dilim(1, m(y_), arasi(0, 7.1, 9.7))
        for sy in (1, -1):
            egik(Vector((m(7.15), 0, 0)), (1, -1.35 * sy, 0), lambda c, sy=sy: 7.0 < c.x / S < 8.7 and -0.05 < sy * c.y / S < 0.95)
            egik(Vector((m(9.65), 0, 0)), (1, 0.3 * sy, 0), lambda c, sy=sy: 9.2 < c.x / S < 9.9 and -0.05 < sy * c.y / S < 0.95)
        for k in range(48): dilim(0, m(2.20 + 0.01 * k), arasi(0, 2.15, 2.7))
        for e_ in (1, 2):
            for k in range(-30, 31): dilim(e_, m(k * 0.03), arasi(e_, 2.15, 2.7))
        for k in range(-32, 33): dilim(1, m(k * SERIT), arasi(0, 7.6, 14.0))
        for k in range(66): dilim(0, m(7.8 + 0.08 * k), arasi(0, 7.6, 14.0))
        def ust_boya(c, n):
            if burun_yani(c, n): return M_ALT_KOYU
            if c.x <= radom_siniri(c.y, c.z): return M_RADOM
            if yama_mi(c): return M_ACIK
            if kapak_mi(c): return M_KREM
            zemin, ar = DIZI[max(-32, min(31, math.floor(c.y / SERIT)))]
            iz = any(a <= c.x < b for a, b in ar)
            if c.x < zemin: return None if iz else M_ON
            if iz: return M_RADOM
        uygula(ust_boya)
    elif govde:                                    # alt yari: radom, burun yani ve hava aligi dis yanlari
        burun_kes()
        for k in range(48): dilim(0, m(2.20 + 0.01 * k), arasi(0, 2.15, 2.7))
        for x_ in (6.3, 9.6): dilim(0, m(x_), lambda f: True)
        for y_ in (-0.8, 0.8): dilim(1, m(y_), arasi(0, 6.3, 9.6))
        def alt_boya(c, n):
            if burun_yani(c, n): return M_ALT_KOYU
            if c.x <= radom_siniri(c.y, c.z): return M_RADOM
            if 6.3 < c.x < 9.6 and abs(c.y) > 0.8 and abs(n.z) < 0.8: return M_ALT_KOYU
        uygula(alt_boya)
        alik = [i for i, mt in enumerate(o.data.materials) if mt == M_ALIK]
        for f in bm.faces:                         # disa bakan ic duvar kahverengimsi yama gibi duruyordu
            c = f.calc_center_median() / S
            if f.material_index in alik and 5.9 < c.x < 6.6 and f.normal.y * c.y > 0.9 * abs(c.y): f.material_index = yuva(M_ALT_KOYU)
    elif ad.startswith("kanat"):                   # firar kenarindaki hareketli yuzeyler: mentese cizgisinin gerisi
        kapak_kes()
        for sy in (1, -1):
            for y in (2.3, 4.3, 6.1): dilim(1, m(sy * y), lambda f: True)
            for y0, y1, off in ((2.3, 4.3, 0.85), (4.3, 6.1, 0.7)):
                egik(Vector((m(w_te(y0) - off), m(sy * y0), 0)), (1, sy * T5, 0),
                     lambda c, sy=sy, y0=y0, y1=y1: y0 < sy * c.y / S < y1)
        def kanat_boya(c, n):
            y = abs(c.y)
            if 2.3 < y < 6.1 and c.x > w_te(y) - (0.85 if y < 4.3 else 0.7): return M_KREM
            if kapak_mi(c): return M_KREM
        uygula(kanat_boya)
    elif ad.startswith("yatay"):
        for sy in (1, -1):
            dilim(1, m(sy * 2.6), lambda f: True)
        uygula(lambda c, n: M_YESIL if abs(c.y) < 2.6 else M_KREM)
    else:                                          # dikey: dis yuz koyu, ic yuzde arkadaki acik panel
        def hat(v): return v_le(v) + 0.42 * (v_te(v) - v_le(v))
        egik(Vector((m(hat(0)), 0, 0)), (1, -(hat(1) - hat(0)), 0))
        for v_ in (0.35, FIN_H - 0.2): dilim(1, m(v_), lambda f: True)
        dk = yuva(M_DIKEY)
        for f in bm.faces:
            if f.material_index not in gri: continue
            c = f.calc_center_median()
            ic = c.z > 0.45 and 0.35 < c.y / S < FIN_H - 0.2 and c.x / S > hat(c.y / S)
            f.material_index = yuva(M_KREM) if ic else dk
    if dikey: bm.transform(MT)
    if P is not None: bm.transform(P)
    bm.to_mesh(o.data); bm.free()

# =====================================================================
# 7) DISA AKTARMA (baski yonunde, duz yuz tablada)
# =====================================================================
FLIP = Matrix.Rotation(math.pi, 4, 'X')
def export_part(fname, o, extra=(), M=None, mirror_local=False):
    t = copy_obj(o, "exp", M)
    ex = [copy_obj(e, e.name, M) for e in extra]
    if mirror_local:
        for q in [t] + ex:
            q.data.transform(Matrix.Scale(-1, 4, (0, 1, 0)))
            bm = bmesh.new(); bm.from_mesh(q.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(q.data); bm.free()
    a0, a1 = bbox(t); c = Vector(((a0.x + a1.x) / 2, (a0.y + a1.y) / 2, a0.z))
    P = Matrix.Translation(-c) @ (Matrix.Scale(-1, 4, (0, 1, 0)) if mirror_local else Matrix.Identity(4)) @ (M if M is not None else Matrix.Identity(4))
    for q in [t] + ex: q.data.transform(Matrix.Translation(-c))
    bm = bmesh.new(); bm.from_mesh(t.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
    n_open, n_fill = fill_holes(bm)
    yaprak_sil(bm); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
    n_shell = shells(bm); n_cok = sum(1 for e in bm.edges if len(e.link_faces) != 2); bm.to_mesh(t.data); bm.free()
    if n_cok: FAIL.append(f"{fname}: {n_cok} kenarda yuz sayisi 2 degil")
    print(f"{fname}: doldurma_oncesi_acik_kenar={n_open} doldurulan_delik={n_fill} kabuk={n_shell}")
    if n_open or n_fill: FAIL.append(f"{fname}: fill_holes oncesi acik kenar={n_open}, doldurulan delik={n_fill}")
    if n_shell != 1: FAIL.append(f"{fname}: kabuk sayisi {n_shell} (1 olmali)")
    nm = nonmanifold(t); a0, a1 = bbox(t); d = a1 - a0
    bm = bmesh.new(); bm.from_mesh(t.data); nb = len([f for f in bm.faces if f.calc_area() > 1.0 and abs(f.normal.z + 1) < 1e-3 and all(abs(v.co.z) < 1e-3 for v in f.verts)]); bm.free()
    vol = vol_cg(t)[0]
    ok = nm == 0 and max(d) <= 200.0 and vol > 0
    print(f"{fname}: acik_kenar={nm} olcu={d.x:.1f}x{d.y:.1f}x{d.z:.1f} mm hacim={vol/1000:.2f} cm3 tabla_yuzu={nb} {'ok' if ok else 'HATA'}")
    if not ok: FAIL.append(f"{fname}: acik_kenar={nm} olcu={max(d):.1f}")
    if nb == 0: FAIL.append(f"{fname}: tablaya oturan duz yuz yok")
    for q in bpy.context.view_layer.objects: q.select_set(False)
    t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.wm.stl_export(filepath=os.path.join(STL_DIR, fname + ".stl"), export_selected_objects=True)
    boya(t, o.name, P)
    for q in ex: q.select_set(True)
    bpy.ops.wm.obj_export(filepath=os.path.join(RENK_DIR, fname + ".obj"), export_selected_objects=True, export_materials=True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(GLB_DIR, fname + ".glb"), export_format='GLB', use_selection=True)
    q = join(fname + "_tabla", [t] + ex); q.hide_render = True; q.hide_viewport = True; TABLA.append(q)

TABLA = []
print("---- KONTROL: parcalar ----")
for fname, o in PARTS:
    nm = o.name; dec = decals.get(nm, [])
    if nm.startswith("govde_alt"): export_part(fname, o, dec, FLIP)
    elif nm == "dikey_sag": export_part(fname, o, dec, MT_INV)
    elif nm == "dikey_sol":  # sol, sag tarafta kurulan halinin aynasi (yerel duzlemde)
        export_part(fname, fin_l_yerel, decals["dikey_sag"], MT_INV, mirror_local=True)
    else: export_part(fname, o, dec)
export_part("11_stand", stand)
remove(fin_l_yerel)      # yalniz STL icin gerekliydi, sahnede kalmasin

# =====================================================================
# 8) SAHNE: montajli ucak standda, render, Blender gorunumu
# =====================================================================
for n, o in PARTS:
    boya(o, o.name, Matrix.Scale(-1, 4, (0, 1, 0)) if o.name == "dikey_sol" else None)
assy = bpy.data.objects.new("KAAN", None); link(assy)
for n, o in PARTS: o.parent = assy
for lst in decals.values():
    for d in lst: d.parent = assy
assy.matrix_world = DISP
bpy.context.view_layer.update()

world = bpy.data.worlds.new("W"); sc.world = world; world.color = (0.78, 0.80, 0.83)
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = True; sh.cavity_type = 'BOTH'
sh.show_specular_highlight = True; sh.show_shadows = False
sc.view_settings.view_transform = 'Standard'
cam = link(bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))); sc.camera = cam
cam.data.clip_start, cam.data.clip_end = 0.5, 20000
DOLGU = 0.5       # dolgu isigi payi: golgeli render ile duz renk render'inin dogrusal karisimi
def dolgulu_render(yol):
    """Workbench'te ek lamba yok; golgede kalan yuzeyler (krem, dikey kuyruk) kendi renginde okunsun diye iki gecis."""
    import numpy as np
    gecis = []
    for isik in ('STUDIO', 'FLAT'):
        sh.light = isik; sc.render.filepath = yol; bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(yol); a = np.empty(len(im.pixels), dtype=np.float32); im.pixels.foreach_get(a)
        a = a.reshape(-1, 4); a[:, :3] = np.where(a[:, :3] <= 0.04045, a[:, :3] / 12.92, ((a[:, :3] + 0.055) / 1.055) ** 2.4)
        gecis.append((im, a))
    sh.light = 'STUDIO'
    (im, a), (im2, b) = gecis
    c = a + (b - a) * DOLGU; r = np.clip(c[:, :3], 0, 1)
    c[:, :3] = np.where(r <= 0.0031308, r * 12.92, 1.055 * r ** (1 / 2.4) - 0.055); c[:, 3] = a[:, 3]
    im.pixels.foreach_set(c.astype(np.float32).ravel()); im.filepath_raw = yol; im.file_format = 'PNG'; im.save()
    bpy.data.images.remove(im); bpy.data.images.remove(im2)
def shot(fname, loc, target, lens=60, ortho=None, res=(1600, 1100)):
    sc.render.resolution_x, sc.render.resolution_y = res
    sh.use_world_space_lighting = fname not in ("render_alt.png", "render_on.png", "render_stand_on.png")   # bu uc bakista isik kamerayla gelir
    cam.location = loc; cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if ortho: cam.data.type = 'ORTHO'; cam.data.ortho_scale = ortho
    else: cam.data.type = 'PERSP'; cam.data.lens = lens
    if not ortho and fname != "render_yakin_1.png":   # kadraj: gorunen her sey sigsin, %6 pay
        bpy.context.view_layer.update()
        ps = [c for o in sc.objects if o.type == 'MESH' and not o.hide_render for v in o.data.vertices for c in o.matrix_world @ v.co]
        yer, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), ps)
        ileri = cam.rotation_euler.to_matrix() @ Vector((0, 0, -1))
        cam.location = yer - ileri * 0.06 * (Vector(target) - yer).length
    dolgulu_render(os.path.join(OUT, fname))

cz = (DISP @ cg).z
shot("render_stand_34.png", (-260, -300, cz + 150), (0, 0, cz - 15), lens=50)
shot("render_stand_yan.png", (0, -600, cz - 10), (0, 0, cz - 10), ortho=330)
shot("render_stand_on.png", (-600, 0, cz - 10), (0, 0, cz - 10), ortho=330)
shot("render_arka_34.png", (300, -230, cz + 110), (10, 0, cz - 5), lens=50)
# ucak duz (stand yok): ust, on, yan - fotograflarla oran karsilastirma
stand.hide_render = True
assy.matrix_world = Matrix.Identity(4); bpy.context.view_layer.update()
cx_ = m(10.7)
shot("render_ust.png", (cx_, 0, 600), (cx_, 0, 0), ortho=330, res=(1600, 1300))
shot("render_on.png", (-600, 0, 3), (0, 0, 3), ortho=200, res=(1600, 1000))
shot("render_yan.png", (cx_, -600, 3), (cx_, 0, 3), ortho=330, res=(1800, 700))
shot("render_alt.png", (cx_, 0, -600), (cx_, 0, 0), ortho=330, res=(1600, 1300))
burun = V(5.2, 0, 0.7)
shot("render_yakin_1.png", burun + Vector((-110, -150, 62)), burun, lens=60)
# parcalar, baski yonunde yan yana
assy.hide_render = True
for o in [d for l in decals.values() for d in l] + [o for _, o in PARTS]: o.hide_render = True
for q, (px, py) in zip(TABLA, [(-215, 95), (-55, 95), (150, 95), (-205, 5), (-90, -5), (15, -5), (110, 0), (185, 0), (-200, -85), (-125, -85), (40, -130)]):
    q.hide_viewport = False; q.hide_render = False; q.location = (px, py, 0)
shot("render_parcalar.png", (0, -420, 520), (0, -20, 0), lens=50)
remove(*TABLA)
for o in [d for l in decals.values() for d in l] + [o for _, o in PARTS]: o.hide_render = False
stand.hide_render = False
assy.matrix_world = DISP; bpy.context.view_layer.update()

# Blender penceresi: mm icin clip, renkli gorunum, duz (yatik olmayan) bakis
from mathutils import Euler
for scr in bpy.data.screens:
    for area in scr.areas:
        if area.type != 'VIEW_3D': continue
        for sp in area.spaces:
            if sp.type != 'VIEW_3D': continue
            sp.clip_start, sp.clip_end = 0.5, 20000
            sp.shading.type = 'SOLID'; sp.shading.color_type = 'MATERIAL'; sp.shading.show_cavity = True; sp.shading.cavity_type = 'BOTH'
            r3 = sp.region_3d; r3.view_location = Vector((0, 0, cz - 20)); r3.view_distance = 520
            r3.view_rotation = Euler((math.radians(72), 0.0, math.radians(-25)), 'XYZ').to_quaternion(); r3.view_perspective = 'PERSP'

# montajli renkli tam model (stand dahil, sergi durusunda)
for q in bpy.context.view_layer.objects: q.select_set(q.type == 'MESH' and q.visible_get())
bpy.ops.wm.obj_export(filepath=os.path.join(RENK_DIR, "00_kaan_tamami.obj"), export_selected_objects=True, export_materials=True, apply_modifiers=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(GLB_DIR, "00_kaan_tamami.glb"), export_format='GLB', use_selection=True)
sc.render.filepath = "//render.png"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "kaan.blend"))
if os.path.exists(os.path.join(OUT, "kaan.blend1")): os.remove(os.path.join(OUT, "kaan.blend1"))
print("SONUC:", "TUM KONTROLLER GECTI" if not FAIL else "HATALAR: " + " | ".join(FAIL))
print("BITTI")
