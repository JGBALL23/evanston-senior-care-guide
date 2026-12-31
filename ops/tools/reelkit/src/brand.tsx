// The Page's look in one place: colours, type, the doorway, the header and the footer.
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export const C = { navy: "#0b2a52", gold: "#dbaf5d", green: "#02534a", paper: "#fcfaf7", sand: "#f5f0e8", ink: "#121a1d", soft: "#46565b" };
export const SERIF = "PF, Georgia, serif";
export const SANS = "DM, Arial, sans-serif";

export type Scene =
  | { kind: "hook"; text: string; sub?: string }
  | { kind: "step"; n: string; text: string; sub?: string }
  | { kind: "number"; value: string; text: string; sub?: string }
  | { kind: "cta"; text: string; url: string; sub?: string };

/** 0 to 1 over `len` frames from `at`; always 1 in a still. */
export const useIn = (at: number, len = 14, still = false) => {
  const f = useCurrentFrame();
  return still ? 1 : interpolate(f, [at, at + len], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
};

const Rise: React.FC<{ at: number; still?: boolean; children: React.ReactNode; style?: React.CSSProperties }> = ({ at, still, children, style }) => {
  const p = useIn(at, 14, still);
  return <div style={{ opacity: p, translate: `0 ${(1 - p) * 36}px`, ...style }}>{children}</div>;
};

/** One scene. `still` draws its finished state, for a carousel slide or a cover. */
export const SceneView: React.FC<{ scene: Scene; series: string; source: string; still?: boolean; opening?: boolean }> = ({ scene, series, source, still: drawn, opening }) => {
  const still = drawn || opening;                          // the first frame is the cover in a feed: never blank
  const { width, height } = useVideoConfig();
  const tall = height / width > 1.5;                       // Reels keep the app's own controls clear at the top and the bottom
  const pad = 90, top = tall ? 250 : 90, bottom = tall ? 360 : 90, dark = scene.kind === "hook" || scene.kind === "cta";
  const ink = dark ? C.paper : C.ink, soft = dark ? "#cdd7e3" : C.soft, big = tall ? 1 : 0.86;
  const len = scene.text.length, size = Math.round((len > 95 ? 66 : len > 62 ? 78 : len > 40 ? 90 : 104) * big);
  return (
    <AbsoluteFill style={{ background: dark ? C.navy : C.paper, fontFamily: SANS, color: ink }}>
      {dark ? <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 26, background: C.gold }} /> : null}
      <div style={{ position: "absolute", left: pad, right: pad, top, bottom, display: "flex", flexDirection: "column" }}>
        <div style={{ fontSize: 30, letterSpacing: 5, fontWeight: 600, color: dark ? C.gold : C.green }}>{series}</div>
        <div style={{ flex: 1, display: "flex", flexDirection: "column", justifyContent: "center" }}>
          {scene.kind === "step" || scene.kind === "number" ? (
            <Rise at={0} still={still} style={{ alignSelf: "flex-start", marginBottom: 56 }}>
              <div style={{ background: C.navy, color: C.gold, borderRadius: "300px 300px 18px 18px", minWidth: 250, padding: scene.kind === "step" ? "78px 54px 44px" : "92px 64px 50px", textAlign: "center",
                fontFamily: SERIF, fontVariantNumeric: "lining-nums", fontSize: Math.round((scene.kind === "step" ? 170 : 150) * big), lineHeight: 1 }}>{scene.kind === "step" ? scene.n : scene.value}</div>
            </Rise>
          ) : null}
          <Rise at={6} still={still}><div style={{ fontFamily: SERIF, fontVariantNumeric: "lining-nums", fontSize: size, lineHeight: 1.14, textWrap: "balance" }}>{scene.text}</div></Rise>
          {scene.sub ? <Rise at={16} still={still}><div style={{ marginTop: 38, fontSize: Math.round(44 * (tall ? 1 : 0.92)), lineHeight: 1.4, color: soft, textWrap: "pretty" }}>{scene.sub}</div></Rise> : null}
          {scene.kind === "cta" ? <Rise at={24} still={still}><div style={{ marginTop: 50, display: "inline-block", background: C.gold, color: C.navy, fontWeight: 600, fontSize: 38, padding: "24px 38px", borderRadius: 14 }}>{scene.url}</div></Rise> : null}
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <Img src={staticFile("mark.png")} style={{ width: 74, height: 74, borderRadius: 14, background: C.paper }} />
          <div style={{ fontFamily: SERIF, fontSize: 32, whiteSpace: "nowrap" }}>Evanston Senior Care Guide</div>
          <div style={{ flex: 1, textAlign: "right", fontSize: 23, lineHeight: 1.35, color: soft }}>{source}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
