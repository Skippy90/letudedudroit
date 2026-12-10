"""Shorts verticaux (1080 × 1920) tirés des vidéos livrées : un extrait tel quel (image et voix déjà validées), une accroche en haut,
de grands sous-titres repris du fichier .srt de la vidéo. Usage : python faire.py liste.json [identifiant]
Chaque entrée : id, video, srt, segments [[début, fin], …] en secondes de la vidéo, accroche (lignes), note."""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
L, H, FPS = 1080, 1920, 30
Y_SCENE, H_SCENE = 680, 510
BLANC = (255, 255, 255)
ROUGE, ROUGE_2, CREME, AMBRE, ENCRE = (218, 41, 28), (160, 24, 16), (251, 243, 228), (255, 201, 74), (59, 9, 6)
POL = "/usr/share/fonts/opentype/inter/"
def police(nom, t): return ImageFont.truetype(POL + nom, t)

def symbole(h):
    """Le symbole de la marque (docs/marque/symbole.svg) en blanc sur fond transparent, hauteur h : un toit et trois étages."""
    k = 4; e = h * k / 310; im = Image.new("RGBA", (int(308 * e) + 2, int(310 * e) + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - 102) * e, (y - 94) * e)
    d.line([P(112, 200), P(256, 104), P(400, 200)], fill=(255, 255, 255, 255), width=int(20 * e), joint="curve")
    for x, y in ((112, 200), (256, 104), (400, 200)):
        cx, cy = P(x, y); r = 10 * e; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 255))
    for y, a in ((216, 255), (284, 217), (352, 178)):
        d.rounded_rectangle([*P(150, y), *P(362, y + 52)], radius=10 * e, fill=(255, 255, 255, a))
    return im.resize((im.width // k, im.height // k), Image.LANCZOS)

def marque(im, d, yc, hsym=86, taille=48, ecart=22):
    """Le symbole à côté du nom, centrés ensemble sur la largeur, à la hauteur yc."""
    f = police("Inter-ExtraBold.otf", taille); nom = "L’étude du droit"; w = d.textlength(nom, font=f); sy = symbole(hsym)
    x0 = (L - (sy.width + ecart + w)) / 2
    im.paste(sy, (int(x0), int(yc - sy.height / 2)), sy)
    d.text((x0 + sy.width + ecart, yc + 4), nom, font=f, fill=BLANC, anchor="lm")

def fond(accroche, sortie, hs=H_SCENE, reseaux=False, geant=None, ys=Y_SCENE, ym=None):
    """Fond 1080 × 1920. Version YouTube : accroche et bandeau « sur la chaîne ». Version réseaux (TikTok, Instagram) :
    pas de bandeau ; si « geant » est donné, un mot ou un nombre très grand ouvre l'accroche, pour que chaque couverture se distingue."""
    im = Image.new("RGB", (L, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H; d.line([(0, y), (L, y)], fill=tuple(int(ROUGE[i] + (ROUGE_2[i] - ROUGE[i]) * k) for i in range(3)))
    marque(im, d, ym or (190 if reseaux else 200))
    bas = ys - 70
    if reseaux and geant:
        n = len(accroche); t = 64 if n <= 2 else 56
        while max(d.textlength(x, font=police("Inter-Black.otf", t)) for x in accroche) > L - 120 and t > 44: t -= 2
        f = police("Inter-Black.otf", t); g = min(200, bas - 296 - 18 - n * (t + 12))
        while d.textlength(geant, font=police("Inter-Black.otf", g)) > L - 120: g -= 4
        fg = police("Inter-Black.otf", g); y0 = bas - n * (t + 12) - 18 - g
        d.text((L / 2, y0 + g / 2), geant, font=fg, fill=AMBRE, anchor="mm")
        for k, x in enumerate(accroche):
            d.text((L / 2, y0 + g + 18 + k * (t + 12) + t / 2), x, font=f, fill=CREME, anchor="mm")
    elif accroche:
        t = 92 if len(accroche) <= 2 else 80
        while True:
            f = police("Inter-Black.otf", t)
            if max(d.textlength(x, font=f) for x in accroche) <= L - 110 or t <= 48: break
            t -= 4
        y = bas - len(accroche) * (t + 14)
        for k, x in enumerate(accroche):
            d.text((L / 2, y + k * (t + 14) + t / 2), x, font=f, fill=AMBRE if k == len(accroche) - 1 and len(accroche) > 1 else CREME, anchor="mm")
    d.rounded_rectangle([0, ys - 14, L, ys + hs + 14], radius=0, fill=(116, 17, 11))
    if not reseaux:
        f1 = police("Inter-SemiBold.otf", 36); tx = "La vidéo complète est sur la chaîne"; w = d.textlength(tx, font=f1); yp = Y_SCENE + 812
        d.rounded_rectangle([(L - w) / 2 - 34, yp, (L + w) / 2 + 34, yp + 76], radius=22, fill=CREME); d.text((L / 2, yp + 38), tx, font=f1, fill=ROUGE, anchor="mm")
    im.save(sortie)

def lire_srt(f):
    out = []
    for b in Path(f).read_text(encoding="utf-8").strip().split("\n\n"):
        x = b.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", x[1]) if len(x) >= 3 else None
        if m:
            g = list(map(int, m.groups())); out.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, " ".join(x[2:])))
    return out

def h(t): return f"{int(t // 3600)}:{int(t // 60 % 60):02d}:{t % 60:05.2f}"

def faire(e, dossier, reseaux=False):
    tmp = Path("/tmp/shorts"); fd = tmp / f"{e['id']}.png"; haut = e.get("haut", 0.84); hs = int(round(L * 1080 * haut / 1920 / 2)) * 2; ys = Y_SCENE + 60 if reseaux else Y_SCENE; nat = e.get("natif")
    if nat: hs, ys = e.get("hauteur_natif", 1000), e.get("y_natif", 250); fond([], fd, hs, True, None, ys, e.get("y_marque", 160))   # « y_natif », « y_marque » : scène plus haute et plus grande (demande du 10 décembre 2026)
    else: fond(e.get("accroche_reseaux", e["accroche"]) if reseaux else e["accroche"], fd, hs, reseaux, e.get("geant"), ys)
    segs = e["segments"]; D = sum(b - a for a, b in segs); srt = lire_srt(e["srt"]); lignes = []
    av, ap = (e.get("avant", 0.0), e.get("apres", 0.0)) if nat else (0.0, 0.0); Dt = av + D + ap; t0 = av
    for a, b in segs:
        for s, f, tx in srt:
            if s >= a - 0.05 and s < b - 0.2: lignes.append((t0 + max(0, s - a), t0 + min(b, f) - a, tx))
        t0 += b - a
    ass = tmp / f"{e['id']}.ass"
    ass.write_text("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
                   "Style: S,Inter,TAILLE,&H00E4F3FB,&H00E4F3FB,&H00060B3B,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,8,MG,MG,MARGE,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
                   .replace("MARGE", str(ys + hs + 70)).replace("TAILLE", str(e.get("taille_sous_titres", 60 if reseaux else 62)))   # « taille_sous_titres » : réglage par short (70 demandé le 10 décembre 2026).replace("MG", "130" if reseaux else "70")
                   + "".join(f"Dialogue: 0,{h(s)},{h(f)},S,,0,0,0,,{tx}\n" for s, f, tx in lignes), encoding="utf-8")
    n = len(segs)
    fige = e.get("fige")
    v = "".join(("" if fige and k == n - 1 else f"[{k}:v]setpts=PTS-STARTPTS[v{k}];") + f"[{k}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b_ - a_ - 0.06:.3f}:d=0.06[a{k}];" for k, (a_, b_) in enumerate(segs))
    a_f, b_f = segs[-1]
    if fige: v += f"[{n - 1}:v]setpts=PTS-STARTPTS,trim=end={fige - a_f:.3f},tpad=stop_mode=clone:stop_duration={b_f - fige + 0.5:.3f}[vf];"
    if nat:   # scène redessinée : seule la voix de l'extrait sert. L'image de la vidéo n'entre pas dans le graphe (jetée dans « nullsink », elle affamait le son quand l'extrait ne part pas du début).
        v = "".join(f"[{k}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b_ - a_ - 0.06:.3f}:d=0.06[a{k}];" for k, (a_, b_) in enumerate(segs))
        c = "".join(f"[a{k}]" for k in range(n)) + f"concat=n={n}:v=0:a=1[ax];[ax]volume={e.get('gain', 0)}dB[ay];"
    else:
        c = "".join((f"[vf][a{k}]" if fige and k == n - 1 else f"[v{k}][a{k}]") for k in range(n)) + f"concat=n={n}:v=1:a=1[vv][ax];[ax]volume={e.get('gain', 0)}dB[ay];"
    sons = [x for x in (e.get("son_debut"), e.get("son_fin")) if x] if nat else []
    c += f"[ay]adelay={int(av * 1000)}:all=1,apad=pad_dur={ap + 0.5:.2f}[az];" if (av or ap) else "[ay]anull[az];"
    if sons:
        k0 = n + 2; c += "".join(f"[{k0 + i}:a]adelay={int((0.08 if x == e.get('son_debut') else av + D + 0.05) * 1000)}:all=1[sx{i}];" for i, x in enumerate(sons))
        c += "[az]" + "".join(f"[sx{i}]" for i in range(len(sons))) + f"amix=inputs={len(sons) + 1}:normalize=0:duration=longest[aa];"
    else: c += "[az]anull[aa];"
    scene = f"[{n + 1}:v]scale={L}:{hs},setsar=1[sc];" if nat else f"[vv]crop=iw:ih*{haut}:0:0,scale={L}:{hs},setsar=1[sc];"
    fc = (v + c + scene + f"[{n}:v][sc]overlay=0:{ys}[x1];color=c=0xFBF3E4:s={L}x10:r={FPS}[bar];"
          f"[x1][bar]overlay=x='-{L}+{L}*t/{Dt:.3f}':y={ys + hs + 14}:shortest=1[x2];[x2]subtitles={ass}:fontsdir={POL}[o]")
    entrees = []
    for k, (a_, b_) in enumerate(segs):
        if nat:   # scène redessinée : la voix de l'extrait est d'abord découpée dans un fichier à part (lue directement dans la vidéo avec un départ différé, elle s'arrêtait au bout d'une demi-seconde)
            w = tmp / f"{e['id']}-voix{k}.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a_:.3f}", "-t", f"{b_ - a_:.3f}", "-i", e["video"], "-vn", "-c:a", "pcm_s16le", str(w)], check=True)
            entrees += ["-i", str(w)]
        else: entrees += ["-ss", f"{a_:.3f}", "-t", f"{b_ - a_:.3f}", "-i", e["video"]]
    sortie = dossier / f"{e['id']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *entrees, "-loop", "1", "-framerate", str(FPS), "-i", str(fd), *(["-i", nat] if nat else []), *sum((["-i", x] for x in sons), []), "-filter_complex", fc, "-map", "[o]", "-map", "[aa]", "-t", f"{Dt:.3f}",
                    "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(sortie)], check=True)
    print(e["id"], round(Dt, 1), "s →", sortie)

if __name__ == "__main__":
    liste = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); reseaux = len(sys.argv) > 3 and sys.argv[3] == "reseaux"; dossier = Path("/tmp/shorts/out-reseaux" if reseaux else "/tmp/shorts/out"); dossier.mkdir(parents=True, exist_ok=True)
    for e in liste:
        if len(sys.argv) < 3 or e["id"] == sys.argv[2]: faire(e, dossier, reseaux)
