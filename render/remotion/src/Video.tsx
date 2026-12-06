import { AbsoluteFill, interpolate, interpolateColors, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { FOND, POLICE, ROUGE_MARQUE } from "./charte";

const BLANC = "#FFFFFF";

export type VideoProps = {
  titre: string;
  matiere: string;
  numero: number;
  narrationSynthetique: boolean;
  suivante?: string; // titre de la vidéo suivante, annoncé sur la carte de fin
};

export const DUREE_OUVERTURE = 4; // secondes, reprise par tools/assembler.py et tools/publication.py
export const DUREE_FIN = 6;

// Apparition douce, décalée de `retard` secondes.
const Apparition: React.FC<{ retard: number; children: React.ReactNode }> = ({ retard, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = spring({ frame: frame - retard * fps, fps, config: { damping: 200 } });
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * 24}px)` }}>{children}</div>;
};

// Le symbole de la chaîne (docs/marque/symbole.svg) : les trois étages s'empilent de bas en haut,
// puis le toit se dessine — la même construction que le bâtiment des vidéos.
const Symbole: React.FC<{ taille: number; retard?: number }> = ({ taille, retard = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const etage = (n: number) => spring({ frame: frame - (retard + 0.15 * n) * fps, fps, config: { damping: 200 } });
  const toit = interpolate(frame, [(retard + 0.5) * fps, (retard + 0.9) * fps], [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const barres = [
    { y: 352, couleur: BLANC, opacite: 0.7 },
    { y: 284, couleur: BLANC, opacite: 0.85 },
    { y: 216, couleur: BLANC, opacite: 1 },
  ];
  return (
    <svg viewBox="104 96 304 316" width={taille} height={taille * 316 / 304}>
      {barres.map((b, n) => (
        <rect key={n} x={150} y={b.y} width={212} height={52} rx={10} fill={b.couleur}
          fillOpacity={b.opacite * etage(n)} transform={`translate(0 ${(1 - etage(n)) * 30})`} />
      ))}
      <path d="M112 200 L256 104 L400 200" fill="none" stroke={BLANC} strokeWidth={20} strokeLinecap="round"
        strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={toit} />
    </svg>
  );
};

// Les trois barres du logo traversent l'écran, décalées, puis le logo se construit à leur place.
// Les instants (0 ; 0,08 ; 0,16 s, sur 0,55 s) sont repris par tools/assembler.py pour les bruitages.
const Balayage: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", pointerEvents: "none" }}>
      {[0, 1, 2].map((n) => {
        const debut = 0.08 * n * fps;
        const x = interpolate(frame, [debut, debut + 0.55 * fps], [-1.1, 1.1],
          { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        return (
          <div key={n} style={{
            position: "absolute", top: `calc(50% + ${(n - 1) * 120 - 45}px)`, left: 0, width: width * 0.9,
            height: 90, borderRadius: 18, backgroundColor: BLANC, opacity: [1, 0.85, 0.7][n],
            transform: `translateX(${x * width}px)`,
          }} />
        );
      })}
    </AbsoluteFill>
  );
};

// Écran centré, avec un fondu vers le noir en sortie (ouverture) ou en entrée (fin),
// pour que les raccords avec les schémas restent doux.
const Ecran: React.FC<{ fondu: "sortie" | "entree"; children: React.ReactNode }> = ({ fondu, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const opacite = fondu === "sortie"
    ? interpolate(frame, [durationInFrames - 12, durationInFrames - 1], [1, 0], { extrapolateLeft: "clamp" })
    : interpolate(frame, [0, 12], [0, 1], { extrapolateRight: "clamp" });
  // Rouge de la marque, qui passe au noir des schémas au raccord (et l'inverse pour la fin).
  const fond = fondu === "sortie"
    ? interpolateColors(frame, [durationInFrames - 14, durationInFrames - 1], [ROUGE_MARQUE, FOND])
    : interpolateColors(frame, [0, 14], [FOND, ROUGE_MARQUE]);
  return (
    <AbsoluteFill style={{ backgroundColor: fond }}>
      <AbsoluteFill
        style={{
          color: BLANC, fontFamily: POLICE, justifyContent: "center", alignItems: "center",
          textAlign: "center", gap: 36, opacity: opacite,
        }}
      >
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Ouverture: React.FC<VideoProps> = ({ titre, matiere, numero }) => (
  <Ecran fondu="sortie">
    <Balayage />
    <Symbole taille={150} retard={0.55} />
    <Apparition retard={0.95}>
      <div style={{ fontSize: 48, fontWeight: 800 }}>L’étude du droit</div>
    </Apparition>
    <Apparition retard={1.3}>
      <div style={{ fontSize: 88, fontWeight: 800, maxWidth: 1600, letterSpacing: -1 }}>{titre.replace(/'/g, "’")}</div>
    </Apparition>
    <Apparition retard={1.8}>
      <div style={{ fontSize: 40, opacity: 0.85 }}>
        {matiere} · vidéo {numero}
      </div>
    </Apparition>
  </Ecran>
);

// « S'abonner » : bouton blanc, un curseur vient cliquer (2,7 s, repris par tools/assembler.py pour le clic),
// le bouton devient « Abonné ✓ ».
const BoutonAbonner: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const clic = 2.7 * fps;
  const abonne = frame >= clic;
  const enfonce = interpolate(frame, [clic - 3, clic, clic + 4], [1, 0.92, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const arrivee = spring({ frame: frame - 1.9 * fps, fps, config: { damping: 200 } });
  const depart = interpolate(frame, [clic + 0.5 * fps, clic + 0.9 * fps], [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "relative", transform: `scale(${enfonce})` }}>
      <div style={{
        padding: "18px 44px", borderRadius: 16, fontSize: 46, fontWeight: 800,
        backgroundColor: abonne ? FOND : BLANC, color: abonne ? BLANC : ROUGE_MARQUE,
      }}>
        {abonne ? "Abonné ✓" : "S’abonner"}
      </div>
      <svg width={46} height={70} viewBox="0 0 0.5 0.8" style={{
        position: "absolute", right: -18, bottom: -46, opacity: arrivee * depart,
        transform: `translate(${(1 - arrivee) * 420}px, ${(1 - arrivee) * 260}px)`,
      }}>
        <path d="M0 0 L0 0.62 L0.16 0.48 L0.3 0.78 L0.4 0.73 L0.27 0.44 L0.47 0.44 Z" fill={BLANC}
          stroke={FOND} strokeWidth={0.03} />
      </svg>
    </div>
  );
};

export const Fin: React.FC<VideoProps> = ({ narrationSynthetique, suivante }) => (
  <Ecran fondu="entree">
    <Symbole taille={150} retard={0.2} />
    <Apparition retard={0.7}>
      <div style={{ fontSize: 72, fontWeight: 800 }}>L’étude du droit</div>
    </Apparition>
    <Apparition retard={1.0}>
      <div style={{ fontSize: 44, fontWeight: 500, opacity: 0.9 }}>Le droit suisse démocratisé, une notion à la fois</div>
    </Apparition>
    <Apparition retard={1.5}>
      <BoutonAbonner />
    </Apparition>
    {suivante ? (
      <Apparition retard={3.1}>
        <div style={{ fontSize: 40, fontWeight: 600 }}>Vidéo suivante : {suivante.replace(/'/g, "’")}</div>
      </Apparition>
    ) : null}
    <Apparition retard={3.5}>
      <div style={{ fontSize: 34, opacity: 0.85 }}>
        Script et sources sur GitHub · Licence CC BY-SA 4.0{narrationSynthetique ? " · Narration synthétique" : ""}
      </div>
    </Apparition>
  </Ecran>
);
