(function(){
"use strict";
var menu=document.getElementById("menu"),nav=document.getElementById("nav");
if(menu&&nav){
 menu.addEventListener("click",function(){var o=nav.classList.toggle("open");menu.setAttribute("aria-expanded",o?"true":"false");menu.setAttribute("aria-label",o?"Close menu":"Open menu")});
 nav.addEventListener("click",function(e){if(e.target.tagName==="A"){nav.classList.remove("open");menu.setAttribute("aria-expanded","false")}});
 document.addEventListener("keydown",function(e){if(e.key==="Escape"&&nav.classList.contains("open")){nav.classList.remove("open");menu.setAttribute("aria-expanded","false");menu.focus()}});
}
var copy=document.getElementById("copy");
if(copy){copy.addEventListener("click",function(){
 var t=document.getElementById("emailv").textContent.trim(),m=document.getElementById("copied");
 function ok(){m.textContent="Email address copied."}
 function fb(){var r=document.createRange();r.selectNodeContents(document.getElementById("emailv"));var s=window.getSelection();s.removeAllRanges();s.addRange(r);m.textContent="Press Ctrl+C (or Cmd+C) to copy the selected address."}
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,fb)}else{fb()}
})}
var svg=document.getElementById("chart");
if(svg){
 var NS="http://www.w3.org/2000/svg",W=640,H=300,N=44,seed=7;
 function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
 var c=[],p=100;
 for(var i=0;i<N;i++){var o=p,d=(rnd()-.47)*7+Math.sin(i/6)*1.6,cl=o+d,hi=Math.max(o,cl)+rnd()*3,lo=Math.min(o,cl)-rnd()*3;c.push({o:o,c:cl,h:hi,l:lo,v:.4+rnd()});p=cl}
 var mn=Math.min.apply(null,c.map(function(x){return x.l})),mx=Math.max.apply(null,c.map(function(x){return x.h}));
 var padT=34,padB=34,pl=14,pr=14,step=(W-pl-pr)/N;
 function y(v){return padT+(mx-v)/(mx-mn)*(H-padT-padB)}
 function x(i){return pl+step*i+step/2}
 function el(n,a,parent){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);(parent||svg).appendChild(e);return e}
 function g(id){var e=el("g",{"class":"layer","data-layer":id});return e}
 var zg=g("zones"),ev=g("poc"),cg=el("g",{}),ema=g("ema"),vw=g("vwap"),sg=g("sig");
 // order: zones behind candles
 svg.insertBefore(zg,svg.firstChild);
 var avg=c.reduce(function(a,b){return a+(b.o+b.c)/2},0)/N;
 // POC: most visited price bin
 var bins={},bw=(mx-mn)/14,best=0,bestK=0;
 c.forEach(function(k){var b=Math.floor(((k.o+k.c)/2-mn)/bw);bins[b]=(bins[b]||0)+k.v;if(bins[b]>best){best=bins[b];bestK=b}});
 var poc=mn+bestK*bw+bw/2;
 el("rect",{x:pl,y:y(mx),width:W-pl-pr,height:y(poc+bw*1.2)-y(mx),fill:"rgba(248,113,113,.10)"},zg);
 el("rect",{x:pl,y:y(poc+bw*1.2),width:W-pl-pr,height:y(poc-bw*1.2)-y(poc+bw*1.2),fill:"rgba(251,191,36,.10)"},zg);
 el("rect",{x:pl,y:y(poc-bw*1.2),width:W-pl-pr,height:y(mn)-y(poc-bw*1.2),fill:"rgba(52,211,153,.10)"},zg);
 [["SELLER",y(mx)+13,"#f87171"],["BATTLE",y(poc)-5,"#fbbf24"],["BUYER",y(mn)-6,"#34d399"]].forEach(function(t){var e=el("text",{x:W-pr-6,y:t[1],"text-anchor":"end","font-size":"10","font-family":"JetBrains Mono,monospace",fill:t[2],opacity:".8"},zg);e.textContent=t[0]});
 // candles
 c.forEach(function(k,i){var up=k.c>=k.o,col=up?"#34d399":"#f87171";
  el("line",{x1:x(i),x2:x(i),y1:y(k.h),y2:y(k.l),stroke:col,"stroke-width":1},cg);
  el("rect",{x:x(i)-step*.3,y:y(Math.max(k.o,k.c)),width:step*.6,height:Math.max(1.5,Math.abs(y(k.o)-y(k.c))),fill:col},cg)});
 // EMAs
 function emaLine(n,col){var a=2/(n+1),e=c[0].c,pts=[];c.forEach(function(k,i){e=i?k.c*a+e*(1-a):k.c;pts.push(x(i)+","+y(e))});el("polyline",{points:pts.join(" "),fill:"none",stroke:col,"stroke-width":1.6,"class":"draw"},ema)}
 emaLine(9,"#22d3ee");emaLine(21,"#3b82f6");emaLine(50,"#a78bfa");
 // POC line
 el("line",{x1:pl,x2:W-pr,y1:y(poc),y2:y(poc),stroke:"#fbbf24","stroke-width":1.4,"stroke-dasharray":"6 4"},ev);
 var pt=el("text",{x:pl+4,y:y(poc)-5,"font-size":"10","font-family":"JetBrains Mono,monospace",fill:"#fbbf24"},ev);pt.textContent="POC";
 // VWAP (anchored at start)
 var cv=0,cp=0,vp=[];c.forEach(function(k,i){var tp=(k.h+k.l+k.c)/3;cv+=k.v;cp+=tp*k.v;vp.push(x(i)+","+y(cp/cv))});
 el("polyline",{points:vp.join(" "),fill:"none",stroke:"#f0abfc","stroke-width":1.6,"stroke-dasharray":"2 3"},vw);
 var vt=el("text",{x:W-pr-4,y:y(cp/cv)-6,"text-anchor":"end","font-size":"10","font-family":"JetBrains Mono,monospace",fill:"#f0abfc"},vw);vt.textContent="AVWAP";
 // signals at illustrative points
 var half=Math.floor(N/2),lowI=0,hiI=half;
 for(i=4;i<half;i++){if(c[i].l<c[lowI||4].l)lowI=i}
 for(i=half;i<N-2;i++){if(c[i].h>c[hiI].h)hiI=i}
 function mark(i,buy){var yy=buy?y(c[i].l)+6:y(c[i].h)-6,s=buy?1:-1;
  el("path",{d:"M"+x(i)+","+yy+" l-5,"+(8*s)+" h10 z",fill:buy?"#34d399":"#f87171"},sg);
  var t=el("text",{x:x(i),y:yy+(buy?22:-14),"text-anchor":"middle","font-size":"10","font-weight":"600","font-family":"JetBrains Mono,monospace",fill:buy?"#34d399":"#f87171"},sg);t.textContent=buy?"BUY":"SELL"}
 mark(lowI||4,true);mark(hiI,false);
 var lay=document.getElementById("layers");
 if(lay)lay.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var on=b.classList.toggle("on");b.setAttribute("aria-pressed",on?"true":"false");
  var gg=svg.querySelector('[data-layer="'+b.getAttribute("data-l")+'"]');if(gg)gg.classList.toggle("off",!on)});
}
})();
