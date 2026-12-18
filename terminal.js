(function(){
"use strict";
var out=document.getElementById("tout"),inp=document.getElementById("tin"),body=document.getElementById("tbody");
if(!out||!inp)return;
var EMAIL="rahulvishwakarma210806@gmail.com",
GH="https://github.com/rahul-vishwakarma210806",
LC="https://leetcode.com/u/rahul_vishwakarma_/",
LI="https://www.linkedin.com/in/rahul-vishwakarma-639b88382/";
var hist=[],hp=0;
function line(txt,cls){var d=document.createElement("div");if(cls)d.className=cls;d.textContent=txt;out.appendChild(d);return d}
function link(label,url,mailto){var d=document.createElement("div");d.appendChild(document.createTextNode(label+" "));var a=document.createElement("a");a.href=url;a.textContent=mailto?EMAIL:url;if(!mailto){a.target="_blank";a.rel="noopener noreferrer"}d.appendChild(a);out.appendChild(d)}
var C={
help:function(){line("Available commands:","h");[["help","show this list"],["about","who I am"],["projects","featured project"],["skills","tools and concepts I use"],["github","GitHub profile"],["leetcode","LeetCode profile"],["linkedin","LinkedIn profile"],["contact","email and links"],["clear","clear the screen"]].forEach(function(r){line("  "+(r[0]+"          ").slice(0,12)+r[1])})},
about:function(){line("Rahul Vishwakarma — Aspiring Software Engineer | Computer Science & AI Student");line("Third-year B.Tech (Computer Science and AI) at Galgotias College of Engineering and Technology, Greater Noida.");line("Interested in software engineering, programming, problem-solving and building practical projects.")},
projects:function(){line("LET'S TRADE BRO","h");line("An independent TradingView indicator (Pine Script v6) for Binance ETHUSDT on the 30-minute chart.");line("Covers POC levels, anchored VWAP, EMAs, RSI/ATR, liquidity sweeps, Fibonacci, flag approximations, a Blue Whale signal, BUY/SELL signals and entry/SL/TP tracking.");var d=document.createElement("div");d.appendChild(document.createTextNode("Details: "));var a=document.createElement("a");a.href="projects.html";a.textContent="projects.html";d.appendChild(a);out.appendChild(d)},
skills:function(){line("Pine Script v6, TradingView","h");line("Technical analysis, volume analysis, market structure analysis");line("EMA, RSI, ATR, VWAP, Fibonacci");line("HTML, CSS, JavaScript")},
github:function(){link("GitHub:",GH)},
leetcode:function(){link("LeetCode:",LC)},
linkedin:function(){link("LinkedIn:",LI)},
contact:function(){link("Email:","mailto:"+EMAIL,true);link("LinkedIn:",LI);link("GitHub:",GH)},
clear:function(){out.innerHTML=""}
};
function run(raw){
 var cmd=raw.trim().toLowerCase();
 var d=document.createElement("div");d.className="cmd";var b=document.createElement("b");b.textContent="rahul@portfolio:~$ ";d.appendChild(b);d.appendChild(document.createTextNode(raw));out.appendChild(d);
 if(!cmd)return;
 hist.push(raw);hp=hist.length;
 if(Object.prototype.hasOwnProperty.call(C,cmd))C[cmd]();else line("command not found: "+cmd+". Type 'help' for the list.","err");
 body.scrollTop=body.scrollHeight;
}
inp.addEventListener("keydown",function(e){
 if(e.key==="Enter"){run(inp.value);inp.value=""}
 else if(e.key==="ArrowUp"){if(hp>0){hp--;inp.value=hist[hp];e.preventDefault()}}
 else if(e.key==="ArrowDown"){if(hp<hist.length-1){hp++;inp.value=hist[hp]}else{hp=hist.length;inp.value=""}e.preventDefault()}
 else if(e.key==="Tab"){e.preventDefault();var v=inp.value.trim().toLowerCase();if(v){var m=Object.keys(C).filter(function(k){return k.indexOf(v)===0});if(m.length===1)inp.value=m[0]}}
});
document.getElementById("tchips").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;run(b.getAttribute("data-c"));inp.focus()});
document.getElementById("term").addEventListener("click",function(e){if(!window.getSelection().toString()&&e.target.tagName!=="A")inp.focus()});
line("Welcome to Rahul's portfolio terminal. Type 'help' to see commands.","h");
})();
