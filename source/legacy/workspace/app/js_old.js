
(function(){
"use strict";
var SLOTS=[["head","Head"],["neck","Neck"],["torso","Torso"],["lhand","Left hand"],["rhand","Right hand"],["lwrist","Wrist (left)"],["rwrist","Wrist (right)"],["lring","Ring (left)"],["rring","Ring (right)"],["belt","Belt"],["legs","Legs"],["feet","Feet"]];
var KEY="bnb-character-v3";
function blank(){
  var s={name:"",bg:"",race:"",rep:"",age:"",height:"",weight:"",eyes:"",hair:"",gold:0,
    base:{brain:0,brawn:0},def:{brain:0,brawn:0},cur:{health:null,nerve:null},adj:{health:0,nerve:0},
    slots:{},pack:[],extraPack:0,knacks:["","",""],scars:"",quirks:"",notes:""};
  SLOTS.forEach(function(x){s.slots[x[0]]={n:"",brain:0,brawn:0};});
  for(var i=0;i<26;i++)s.pack.push("");
  return s;
}
var S=blank();
var mem=null;
function load(){
  try{var t=localStorage.getItem(KEY);if(t){merge(JSON.parse(t));return;}}catch(e){}
  if(mem){try{merge(JSON.parse(mem));}catch(e){}}
}
function merge(o){
  var b=blank();
  if(!o||typeof o!=="object")return;
  Object.keys(b).forEach(function(k){
    if(!(k in o))return;
    if(k==="slots"){SLOTS.forEach(function(x){var v=o.slots&&o.slots[x[0]];if(v)b.slots[x[0]]={n:String(v.n||""),brain:num(v.brain),brawn:num(v.brawn)};});}
    else if(k==="base"||k==="adj"||k==="def"){["brain","brawn","health","nerve"].forEach(function(f){if(o[k]&&f in o[k]&&f in b[k])b[k][f]=num(o[k][f]);});}
    else if(k==="cur"){["health","nerve"].forEach(function(f){var v=o.cur&&o.cur[f];b.cur[f]=(v===null||v===undefined)?null:num(v);});}
    else if(k==="pack"||k==="knacks"){if(Array.isArray(o[k]))o[k].forEach(function(v,i){if(i<b[k].length)b[k][i]=String(v||"");});}
    else if(k==="gold"||k==="extraPack"){b[k]=num(o[k]);}
    else{b[k]=String(o[k]==null?"":o[k]);}
  });
  S=b;
}
function save(){
  var t=JSON.stringify(S);mem=t;
  try{localStorage.setItem(KEY,t);}catch(e){}
}
function num(v){var n=parseInt(v,10);return isFinite(n)?n:0;}
function sgn(n){return (n>=0?"+":"−")+Math.abs(n);}

/* derived */
function gear(stat){var t=0;SLOTS.forEach(function(x){t+=S.slots[x[0]][stat];});return t;}
function total(stat){return S.base[stat]+gear(stat);}
function defOf(stat){return 10+total(stat);}
var POOL={health:{stat:"brawn",name:"Brawn",pc:"brawn"},nerve:{stat:"brain",name:"Brain",pc:"brain"}};
function maxOf(p){return Math.max(1,10+total(POOL[p].stat)-S.adj[p]);}
function curOf(p){var m=maxOf(p);var c=S.cur[p];if(c===null)return m;return Math.max(0,Math.min(c,m));}
function setCur(p,v){var m=maxOf(p);v=Math.max(0,Math.min(m,v));S.cur[p]=(v>=m)?null:v;}

/* ui builders */
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e;}
function buildStat(host,statKey,title,sub,pool){
  host.textContent="";
  var bar=el("div","bar");bar.appendChild(el("span",null,title));host.appendChild(bar);
  var bd=el("div","bd");host.appendChild(bd);
  // tier 1: the pool (looked at most)
  var pl=el("div","pool");bd.appendChild(pl);
  var top=el("div","top");pl.appendChild(top);
  var left=el("div");left.appendChild(el("div","f",POOL[pool].name+" now / max"));
  var big=el("div","big");left.appendChild(big);top.appendChild(left);
  var right=el("div","hint");top.appendChild(right);
  var pm=el("div","pm");
  var dn=el("button","btn alt","− 1 hurt"),up=el("button","btn alt","+ 1 heal");
  var dn5=el("button","btn alt","− 5");
  pm.appendChild(dn5);pm.appendChild(dn);pm.appendChild(up);pl.appendChild(pm);
  dn.onclick=function(){setCur(pool,curOf(pool)-1);changed();};
  dn5.onclick=function(){setCur(pool,curOf(pool)-5);changed();};
  up.onclick=function(){setCur(pool,curOf(pool)+1);changed();};
  var status=el("div","status");status.hidden=true;pl.appendChild(status);
  // tier 2: Modifier and Defense
  var two=el("div","two");bd.appendChild(two);
  var bTot=el("div","box lg");bTot.appendChild(el("div","l","Modifier"));var tv=el("div","v","+0");bTot.appendChild(tv);bTot.appendChild(el("div","n","Base + Gear"));
  var bDef=el("div","box lg");bDef.appendChild(el("div","l",title+" Defense"));var dbig=el("div","v","10");bDef.appendChild(dbig);bDef.appendChild(el("div","n","10 + Modifier"));
  two.appendChild(bTot);two.appendChild(bDef);
  // tier 3: Base, Gear, Quirks or Scars (changes rarely)
  var three=el("div","three");bd.appendChild(three);
  var bBase=el("div","box sm"),bGear=el("div","box sm"),bAdj=el("div","box sm");
  bBase.appendChild(el("div","l","Base (upgrade)"));
  var st=el("div","step");
  var m=el("button",null,"−"),p=el("button",null,"+");
  var bv=el("div","v","0");bv.style.minWidth="30px";
  st.appendChild(m);st.appendChild(bv);st.appendChild(p);bBase.appendChild(st);
  m.onclick=function(){S.base[statKey]--;changed();};
  p.onclick=function(){S.base[statKey]++;changed();};
  bGear.appendChild(el("div","l","Gear"));var gv=el("div","v","+0");bGear.appendChild(gv);
  bAdj.appendChild(el("div","l",(pool==="health"?"Scars":"Quirks")+" (untreated)"));
  var st2=el("div","step");
  var am=el("button",null,"−"),ap=el("button",null,"+");
  var av=el("div","v","0");av.style.minWidth="30px";
  st2.appendChild(am);st2.appendChild(av);st2.appendChild(ap);bAdj.appendChild(st2);
  am.onclick=function(){S.adj[pool]=Math.max(0,S.adj[pool]-1);changed();};
  ap.onclick=function(){S.adj[pool]++;changed();};
  three.appendChild(bBase);three.appendChild(bGear);three.appendChild(bAdj);
  host._u=function(){
    bv.textContent=sgn(S.base[statKey]);
    gv.textContent=sgn(gear(statKey));
    tv.textContent=sgn(total(statKey));
    dbig.textContent=String(defOf(statKey));
    var mx=maxOf(pool),cu=curOf(pool);
    big.textContent="";big.appendChild(document.createTextNode(String(cu)));
    var sm=el("small",null," / "+mx+" MAX");big.appendChild(sm);
    var tm=total(statKey);right.textContent="10 "+(tm<0?"− ":"+ ")+Math.abs(tm)+(S.adj[pool]?" − "+S.adj[pool]:"")+" = "+mx;
    av.textContent=String(S.adj[pool]);
    if(cu<=0){status.hidden=false;status.textContent=(pool==="health")
      ?"Dead in 10 minutes unless tended. Tended: wake with 1 Brawn, Max −1, roll a scar."
      :"Brain Dead. Lost for good in an hour unless calmed. Calmed: wake with 1 Brain, Max −1, roll a quirk.";}
    else status.hidden=true;
  };
}
function buildSlots(){
  var host=document.getElementById("slots");host.textContent="";
  SLOTS.forEach(function(x){
    var k=x[0],d=S.slots[k];
    var s=el("div","slot");s.appendChild(el("div","nm",x[1]));
    var inp=el("input");inp.type="text";inp.value=d.n;inp.setAttribute("aria-label",x[1]+" item");
    inp.oninput=function(){S.slots[k].n=inp.value;save();};
    s.appendChild(inp);
    var mods=el("div","mods");
    [["brain","Brain"],["brawn","Brawn"]].forEach(function(f){
      var w=el("div");w.appendChild(el("span",null,f[1]));
      var i=el("input");i.type="number";i.inputMode="numeric";i.value=d[f[0]]||0;i.setAttribute("aria-label",x[1]+" "+f[1]);
      i.onchange=function(){S.slots[k][f[0]]=num(i.value);changed();};
      w.appendChild(i);mods.appendChild(w);
    });
    s.appendChild(mods);host.appendChild(s);
  });
}
function buildPack(){
  var host=document.getElementById("pack");host.textContent="";
  var n=6+Math.max(0,S.extraPack);n=Math.min(n,S.pack.length);
  for(var i=0;i<n;i++){
    (function(i){
      var inp=el("input");inp.type="text";inp.value=S.pack[i];inp.placeholder=(i+1)+(i>=6?" (extra)":"");
      inp.oninput=function(){S.pack[i]=inp.value;save();updPackCount();};
      host.appendChild(inp);
    })(i);
  }
  updPackCount();
}
function updPackCount(){
  var n=6+Math.max(0,S.extraPack);n=Math.min(n,S.pack.length);
  var used=0;for(var i=0;i<n;i++)if(S.pack[i].trim())used++;
  document.getElementById("packCount").textContent=used+" / "+n+" slots";
}
function buildKnacks(){
  var host=document.getElementById("knacks");host.textContent="";
  S.knacks.forEach(function(v,i){
    var w=el("div");w.style.marginBottom="6px";
    w.appendChild(el("label","f","Knack "+(i+1)));
    var inp=el("input");inp.type="text";inp.value=v;
    inp.oninput=function(){S.knacks[i]=inp.value;save();};
    w.appendChild(inp);host.appendChild(w);
  });
}

/* bind simple fields */
function bindFields(){
  document.querySelectorAll("[data-k]").forEach(function(e){
    var k=e.getAttribute("data-k");
    if(e.type==="number")e.value=S[k]||0;else e.value=S[k]==null?"":S[k];
    e.oninput=function(){
      if(e.type==="number"){S[k]=num(e.value);if(k==="extraPack"){buildPack();}}else S[k]=e.value;
      save();
    };
  });
  document.querySelectorAll("[data-gold]").forEach(function(b){
    b.onclick=function(){S.gold=num(S.gold)+num(b.getAttribute("data-gold"));document.querySelector('[data-k="gold"]').value=S.gold;save();};
  });
}

function shift(a,b){if(S.base[a]>=5||S.base[b]<=-5)return;S.base[a]++;S.base[b]--;changed();}
document.getElementById("shBrain").onclick=function(){shift("brain","brawn");};
document.getElementById("shBrawn").onclick=function(){shift("brawn","brain");};
document.getElementById("shReset").onclick=function(){S.base.brain=0;S.base.brawn=0;changed();};
function changed(){save();refresh();}
function refresh(){
  document.getElementById("card-brain")._u();
  document.getElementById("card-brawn")._u();
  updRoll();
}

/* rest */
var breathPool="nerve";
function restNote(t){document.getElementById("restNote").textContent=t;}
function setSeg(ids,on){ids.forEach(function(id){document.getElementById(id).classList.toggle("on",id===on);});}
document.getElementById("bpHealth").onclick=function(){breathPool="health";setSeg(["bpHealth","bpNerve"],"bpHealth");};
document.getElementById("bpNerve").onclick=function(){breathPool="nerve";setSeg(["bpHealth","bpNerve"],"bpNerve");};
function d(n){return 1+Math.floor(Math.random()*n);}
document.getElementById("restBreath").onclick=function(){
  var r=d(6);setCur(breathPool,curOf(breathPool)+r);changed();
  restNote("Caught your breath: rolled 1d6 = "+r+", +"+r+" "+POOL[breathPool].name+". Once per delve.");
};
document.getElementById("restCamp").onclick=function(){
  var msg=[];
  ["nerve","health"].forEach(function(p){
    var lost=maxOf(p)-curOf(p);var back=Math.ceil(lost/2);setCur(p,curOf(p)+back);
    msg.push(POOL[p].name+" +"+back);
  });
  changed();restNote("Camp: "+msg.join(", ")+". The Referee rolls for wanderers.");
};
document.getElementById("restSafe").onclick=function(){
  S.cur.health=null;S.cur.nerve=null;changed();restNote("Safe rest: Brain and Brawn are full.");
};

/* roller */
var R={stat:"brain",mode:"norm",dc:""};
var logArr=[];
function updRoll(){
  var t=total(R.stat);
  var b=document.getElementById("rollBtn");
  var ex=num(document.getElementById("extra").value);
  var tot=t+ex;
  b.textContent="Roll 1d20 "+sgn(tot);
  document.querySelectorAll("#dcChips .chip").forEach(function(c){c.classList.toggle("on",String(c.getAttribute("data-dc"))===String(R.dc));});
}
document.getElementById("rsBrawn").onclick=function(){R.stat="brawn";setSeg(["rsBrawn","rsBrain"],"rsBrawn");updRoll();};
document.getElementById("rsBrain").onclick=function(){R.stat="brain";setSeg(["rsBrawn","rsBrain"],"rsBrain");updRoll();};
document.getElementById("rmAdv").onclick=function(){R.mode="adv";setSeg(["rmAdv","rmNorm","rmDis"],"rmAdv");};
document.getElementById("rmNorm").onclick=function(){R.mode="norm";setSeg(["rmAdv","rmNorm","rmDis"],"rmNorm");};
document.getElementById("rmDis").onclick=function(){R.mode="dis";setSeg(["rmAdv","rmNorm","rmDis"],"rmDis");};
document.getElementById("extra").oninput=updRoll;
document.getElementById("dc").oninput=function(){R.dc=this.value;updRoll();};
document.querySelectorAll("#dcChips .chip").forEach(function(c){
  c.onclick=function(){R.dc=c.getAttribute("data-dc");document.getElementById("dc").value=R.dc;updRoll();};
});
function addLog(s){logArr.unshift(s);logArr=logArr.slice(0,6);var u=document.getElementById("log");u.textContent="";logArr.forEach(function(x){u.appendChild(el("li",null,x));});}
document.getElementById("rollBtn").onclick=function(){
  var a=d(20),b2=(R.mode==="norm")?null:d(20);
  var kept=a;
  if(b2!==null)kept=(R.mode==="adv")?Math.max(a,b2):Math.min(a,b2);
  var ex=num(document.getElementById("extra").value);
  var mod=total(R.stat)+ex;
  var tot=kept+mod;
  var out=document.getElementById("rollOut");out.hidden=false;out.textContent="";
  out.appendChild(el("div","n",String(tot)));
  var detail=(b2===null?"1d20: "+a:"2d20: "+a+" and "+b2+" ("+(R.mode==="adv"?"keep higher":"keep lower")+"), kept "+kept)+" "+sgn(mod)+" ("+(R.stat==="brawn"?"Brawn":"Brain")+""+(ex?" + extra":"")+")";
  out.appendChild(el("div","d",detail));
  var dcv=(R.dc===""||R.dc==null)?null:num(R.dc);
  var tag,good=null;
  if(kept===20){tag="Natural 20: critical success";good=true;}
  else if(kept===1){tag="Natural 1: fumble";good=false;}
  else if(dcv!==null){good=tot>=dcv;tag=(good?"Success":"Fail")+" vs DC "+dcv;}
  if(tag){var t=el("div","tag"+(good?"":" bad"),tag);out.appendChild(t);}
  addLog((R.stat==="brawn"?"Brawn":"Brain")+" roll: "+tot+(tag?" ("+tag+")":""));
};
document.querySelectorAll("[data-die]").forEach(function(b){
  b.onclick=function(){
    var n=num(b.getAttribute("data-die"));
    var crit=document.getElementById("critDmg").checked;
    var r1=(n===1)?1:d(n),r2=crit?((n===1)?1:d(n)):null;
    var tot=r1+(r2||0);
    var out=document.getElementById("dmgOut");out.hidden=false;out.textContent="";
    out.appendChild(el("div","n",String(tot)));
    out.appendChild(el("div","d",(n===1?"Fists":"1d"+n)+": "+r1+(r2!==null?" + "+r2+" (critical, rolled twice)":"")+" damage"));
    addLog("Damage "+(n===1?"fists":"1d"+n)+(crit?" crit":"")+": "+tot);
  };
});

/* backup */
function note(t){document.getElementById("ioNote").textContent=t;}
document.getElementById("copyBtn").onclick=function(){
  var t=JSON.stringify(S);var io=document.getElementById("io");io.value=t;io.focus();io.select();
  var done=false;
  try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){note("Copied. Paste it somewhere safe.");},function(){note("Select all and copy the code in the box.");});done=true;}}catch(e){}
  if(!done)note("Select all and copy the code in the box.");
};
document.getElementById("loadBtn").onclick=function(){
  var t=document.getElementById("io").value.trim();
  if(!t){note("Paste a saved character into the box first.");return;}
  try{var o=JSON.parse(t);merge(o);save();init();note("Character loaded.");}
  catch(e){note("That doesn't look like a saved character.");}
};
var resetArmed=false;
document.getElementById("resetBtn").onclick=function(){
  var b=this;
  if(!resetArmed){resetArmed=true;b.textContent="Tap again to erase";setTimeout(function(){resetArmed=false;b.textContent="New character";},3500);return;}
  resetArmed=false;b.textContent="New character";S=blank();save();init();note("Started a fresh character.");
};

function init(){
  buildStat(document.getElementById("card-brain"),"brain","Brain","wits · lore · will. Your Modifier adds to rolls.","nerve");
  buildStat(document.getElementById("card-brawn"),"brawn","Brawn","might · speed · grit. Your Modifier adds to rolls.","health");
  buildSlots();buildPack();buildKnacks();bindFields();refresh();
}
load();init();
})();
