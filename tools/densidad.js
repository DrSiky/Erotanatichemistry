#!/usr/bin/env node
// Comprueba el reparto espacial de los mapas radiales: separación mínima entre nodos y ocupación por celda (sector × anillo).
//   node tools/densidad.js [nodes.jsonl]      informe por vista
// Usa la misma función layout() que el visor (bloque entre /*LAYOUT>*/ y /*<LAYOUT*/ de src/template.html).
const fs=require('fs'),path=require('path'),vm=require('vm');
const S=path.join(__dirname,'..','src');
const tpl=fs.readFileSync(path.join(S,'template.html'),'utf8');
const m=tpl.match(/\/\*LAYOUT>\*\/([\s\S]*?)\/\*<LAYOUT\*\//);if(!m){console.error('sin bloque LAYOUT en template.html');process.exit(2);}
const ctx={window:{}};vm.createContext(ctx);vm.runInContext(fs.readFileSync(path.join(S,'config.js'),'utf8'),ctx);
const file=process.argv[2]||path.join(S,'data','nodes.jsonl');
ctx.NODES=fs.readFileSync(file,'utf8').split('\n').filter(Boolean).map(JSON.parse);ctx.VIEWS=ctx.window.ATLAS_CFG.VIEWS;
vm.runInContext(m[1]+';this.layout=layout;this.LAYOUT_MIN=LAYOUT_MIN;',ctx);
let bad=0;
for(const v in ctx.VIEWS){const L=ctx.layout(v);const P=Object.entries(L.pos);if(!P.length)continue;
  let dmin=1e9,pair=null;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i][1],b=P[j][1];const d=Math.hypot(a.x-b.x,a.y-b.y);if(d<dmin){dmin=d;pair=[P[i][0],P[j][0]];}}
  const cells={};ctx.NODES.filter(n=>n.vw===v).forEach(n=>{const k=n.sp+'·'+n.ring;cells[k]=(cells[k]||0)+1;});
  const top=Object.entries(cells).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([k,c])=>k+'='+c).join(' ');
  const close=[];for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i][1],b=P[j][1];if(Math.hypot(a.x-b.x,a.y-b.y)<ctx.LAYOUT_MIN)close.push(1);}
  const ok=dmin>=ctx.LAYOUT_MIN-1e-6;if(!ok)bad++;
  console.log((ok?'ok ':'MAL')+' '+v.padEnd(4)+' nodos '+String(P.length).padStart(4)+' · sep. mínima '+dmin.toFixed(2)+' ('+pair.join(' / ')+') · pares por debajo de '+ctx.LAYOUT_MIN+': '+close.length+' · celdas más llenas: '+top);}
process.exit(bad?1:0);
