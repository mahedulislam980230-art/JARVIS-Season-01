import React from "react";
import {registerRoot} from "remotion";
import {Composition} from "remotion";
import {AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from "remotion";
import episode from "../public/episode.json";

const Scene = ({scene,index,totalFrames}) => {
  const f=useCurrentFrame();
  const {fps}=useVideoConfig();
  const enter=spring({frame:f,fps,config:{damping:16}});
  const bob=Math.sin(f/13)*9;
  const wave=Math.sin(f/8)*13;
  const bg=["#d7eff0","#f8dfb5","#dce8ff","#d9efd7","#f5d7e8"][index%5];
  return <AbsoluteFill style={{background:bg,fontFamily:"Noto Sans Bengali, sans-serif",overflow:"hidden"}}>
    <div style={{position:"absolute",inset:0,background:"radial-gradient(circle at 80% 20%,#ffffff99,transparent 35%)"}}/>
    <div style={{position:"absolute",top:90,left:55,fontSize:25,fontWeight:900,color:"#153d4b"}}>JARVIS • KNOWLEDGE</div>
    <svg viewBox="0 0 1080 1920" style={{position:"absolute",width:"100%",height:"100%"}}>
      <circle cx="850" cy="420" r="180" fill="#f4b52e" opacity=".9"/>
      <path d="M0 1150 Q250 950 500 1150 T1080 1100 V1920 H0Z" fill="#79a99c"/>
      <path d="M0 1300 Q300 1120 600 1300 T1080 1250 V1920 H0Z" fill="#477d76"/>
      <g transform={`translate(540 ${1020+bob})`}>
        <ellipse cx="0" cy="470" rx="170" ry="55" fill="#244c4c" opacity=".18"/>
        <path d="M-110 160 Q-150 330 -125 490 L125 490 Q150 330 110 160Z" fill="#f5f1e8" stroke="#24424b" strokeWidth="9"/>
        <path d={`M-95 210 Q-210 250 -210 ${320+wave} L-175 ${340+wave} Q-130 300 -80 300`} fill="none" stroke="#bd8056" strokeWidth="34" strokeLinecap="round"/>
        <path d={`M95 210 Q205 245 210 ${290-wave} L185 ${310-wave}`} fill="none" stroke="#bd8056" strokeWidth="34" strokeLinecap="round"/>
        <circle cx="0" cy="55" r="145" fill="#c98e65" stroke="#24424b" strokeWidth="9"/>
        <path d="M-142 30 Q-130 -135 0 -130 Q140 -120 145 30 Q90 -25 0 -20 Q-80 -20 -142 30Z" fill="#f7f2e8" stroke="#24424b" strokeWidth="9"/>
        <circle cx="-52" cy="50" r="38" fill="#fff" stroke="#24424b" strokeWidth="8"/>
        <circle cx="52" cy="50" r="38" fill="#fff" stroke="#24424b" strokeWidth="8"/>
        <circle cx="-52" cy="52" r="13" fill="#243c4c"/><circle cx="52" cy="52" r="13" fill="#243c4c"/>
        <path d="M-30 130 Q0 165 32 130" fill="none" stroke="#713b36" strokeWidth="10" strokeLinecap="round"/>
        <path d="M-90 -55 Q0 -105 90 -55" fill="none" stroke="#24424b" strokeWidth="12"/>
      </g>
      <g fill="#fff" opacity=".7">
        <circle cx="170" cy="560" r="28"/><circle cx="920" cy="740" r="18"/><circle cx="180" cy="900" r="14"/>
      </g>
    </svg>
    <div style={{position:"absolute",top:300,left:70,right:70,textAlign:"center",fontSize:58,fontWeight:900,color:"#173c4b",opacity:enter,transform:`translateY(${(1-enter)*55}px)`}}>
      {scene.title_bn}
    </div>
    <div style={{position:"absolute",bottom:260,left:55,right:55,padding:"34px 38px",borderRadius:35,background:"#102f3de8",color:"white",textAlign:"center",opacity:enter,transform:`translateY(${(1-enter)*70}px)`}}>
      <div style={{fontSize:43,fontWeight:800,lineHeight:1.45}}>{scene.line_bn}</div>
      <div style={{height:2,background:"#ffffff55",margin:"22px 0"}}/>
      <div style={{fontSize:31,lineHeight:1.35}}>{scene.line_en}</div>
    </div>
    <div style={{position:"absolute",bottom:90,left:60,right:60,height:8,background:"#173c4b33",borderRadius:20}}>
      <div style={{height:8,width:`${Math.min(100,(f/totalFrames)*100)}%`,background:"#e88b36",borderRadius:20}}/>
    </div>
  </AbsoluteFill>;
};

const Root=()=> <Composition id="JARVIS" component={Main} durationInFrames={1500} fps={30} width={1080} height={1920} defaultProps={{}} />;
const Main=()=> {
  const total=episode.scenes.length*300;
  const frame=useCurrentFrame();
  const index=Math.min(episode.scenes.length-1,Math.floor(frame/300));
  const local=frame%300;
  return <AbsoluteFill>
    <Scene scene={episode.scenes[index]} index={index} totalFrames={total}/>
    {index===0 && local===0 ? null : null}
    <Audio src={staticFile("voice.mp3")} volume={1}/>
  </AbsoluteFill>;
};
registerRoot(Root);
