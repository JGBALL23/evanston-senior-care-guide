import React from "react";
import { AbsoluteFill, Composition, Series, Still, cancelRender, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Scene, SceneView } from "./brand";
import sample from "../posts/holiday-visit.json";

const hold = delayRender("fonts");
Promise.all([["PF", "pf600", "600"], ["DM", "dm400", "400"], ["DM", "dm600", "600"]].map(async ([family, file, weight]) => {
  const f = new FontFace(family, `url(${staticFile(file + ".woff2")})`, { weight }); await f.load(); document.fonts.add(f);
})).then(() => continueRender(hold), cancelRender);

export type Post = { series: string; source: string; scenes: (Scene & { seconds?: number })[] };
const FPS = 30;
/** Reading time: 1.3 s to arrive and settle, then about 3.3 words a second; never under 2.6 s. */
export const frames = (s: Scene & { seconds?: number }) => Math.round(FPS * (s.seconds ?? Math.max(2.6, 1.3 + `${s.text} ${s.sub ?? ""}`.trim().split(/\s+/).length / 3.3)));

const Fade: React.FC<{ len: number; last: boolean; children: React.ReactNode }> = ({ len, last, children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: last ? 1 : interpolate(f, [len - 7, len], [1, 0], { extrapolateLeft: "clamp" }) }}>{children}</AbsoluteFill>;
};
const Reel: React.FC<Post> = ({ scenes, series, source }) => (
  <AbsoluteFill style={{ background: "#fcfaf7" }}><Series>{scenes.map((s, i) => (
    <Series.Sequence key={i} durationInFrames={frames(s)}><Fade len={frames(s)} last={i === scenes.length - 1}><SceneView scene={s} series={series} source={source} opening={i === 0} /></Fade></Series.Sequence>
  ))}</Series></AbsoluteFill>
);
const Slide: React.FC<Post & { index: number }> = ({ scenes, series, source, index }) => <SceneView scene={scenes[index]} series={series} source={source} still />;

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Reel" component={Reel} width={1080} height={1920} fps={FPS} durationInFrames={300} defaultProps={sample as unknown as Post}
      calculateMetadata={({ props }) => ({ durationInFrames: props.scenes.reduce((a, s) => a + frames(s), 0) })} />
    <Still id="Slide" component={Slide} width={1080} height={1350} defaultProps={{ ...(sample as unknown as Post), index: 0 }} />
  </>
);
