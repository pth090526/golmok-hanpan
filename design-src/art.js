// mode: fg | bg | full | splash
const HAM=(cx,cy,s)=>`<g transform="translate(${cx} ${cy}) scale(${s}) rotate(-32)">
 <rect x="-22" y="-40" width="44" height="300" rx="18" fill="#c27a34" stroke="#5a3b22" stroke-width="10"/>
 <rect x="-22" y="170" width="44" height="22" fill="#5a3b22"/>
 <rect x="-130" y="-120" width="260" height="105" rx="20" fill="#3b2a1e"/>
 <rect x="-130" y="-120" width="260" height="30" rx="14" fill="#5b4636"/>
</g>`;
const SPARK=(cx,cy,s)=>`<g transform="translate(${cx} ${cy}) scale(${s})" stroke="#e0892b" stroke-width="16" stroke-linecap="round">
 <line x1="0" y1="-70" x2="0" y2="-110"/><line x1="55" y1="-50" x2="85" y2="-78"/><line x1="-55" y1="-50" x2="-85" y2="-78"/></g>`;
function art(mode){
  const W=mode==='splash'?2732:1024,H=W;
  let bg=`<rect width="${W}" height="${H}" fill="#fbf3e2"/>`;
  const ring=(cx,cy,r)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#f2c94c"/><circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#e0892b" stroke-width="${r*0.06}"/>`;
  const mark=(cx,cy,k,t=true)=>`${ring(cx,cy-30*k,215*k)}${HAM(cx+20*k,cy-70*k,0.95*k)}${SPARK(cx-175*k,cy-95*k,0.7*k)}
   ${t?'':'<!--'}<text x="${cx}" y="${cy+215*k}" text-anchor="middle" font-family="Black Han Sans" font-size="${190*k}" fill="#2b1d12" stroke="#fbf3e2" stroke-width="${18*k}" paint-order="stroke">한판</text>${t?'':'-->'}`;
  let body='';
  if(mode==='bg') body=bg;
  if(mode==='fg') body=mark(512,525,0.95);           // 안전영역(중앙 66%) 안
  if(mode==='full') body=bg+mark(512,470,1.12);
  if(mode==='splash') body=bg+mark(1366,1180,1.35,false)+
     `<text x="1366" y="1760" text-anchor="middle" font-family="Black Han Sans" font-size="230" fill="#2b1d12">골목한판</text>
      <text x="1366" y="1900" text-anchor="middle" font-family="Noto Sans KR" font-weight="700" font-size="96" fill="#8a5a2b">우리 세대 추억 리듬 놀이</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${body}</svg>`;
}
module.exports=art;
