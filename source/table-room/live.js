/* Server mode. The demo build leaves this file out; --live adds it after the page script. */
(function(){
var API="api.php",PREF="bnb-table-live-v1",prefs=PREF;
var key="",role="",playerKey="",rev=0,lastMsg=0,shadow={},incoming={},ids=null,pending=0,chain=Promise.resolve(),offline=false,timer=null,sig="";
var LISTS={weapons:1,items:1,sq:1},COUNTERS={wealth:1,now:1};
function copy(x){return JSON.parse(JSON.stringify(x));}
function same(a,b){return JSON.stringify(a)===JSON.stringify(b);}

/* one request at a time, so changes reach the server in the order they were made */
function call(body){
  /* fixed now, so a queued change can never land on a table opened later */
  var data=JSON.stringify(Object.assign({key:key},body));
  var run=chain.then(function(){
    return fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:data})
      .then(function(r){return r.json().then(function(j){if(!r.ok){var e=new Error(j.error||"The server refused.");e.status=r.status;throw e;}return j;});});
  });
  chain=run.catch(function(){});
  return run;
}
function failed(e){
  if(e.status===401){stop();gate(e.message);return;}
  if(e.status===503){stop();location.href="setup.php";return;}
  toast(e.status?e.message:"No connection. Trying again.");
}
function send(body){
  pending++;
  return call(body).then(function(j){pending--;sync();return j;},function(e){
    pending--;
    /* reload from the server so the screen never shows a change that was not saved */
    rev=0;shadow={};S.heroes=[];ids=null;incoming={};failed(e);sync();throw e;
  });
}

/* what changed on this phone since the server last saw it */
function diff(a,b,path,ops,name){
  if(LISTS[name]){
    a.forEach(function(x){if(!b.some(function(y){return y.id===x.id;}))ops.push({op:"del",path:path.concat({id:x.id})});});
    b.forEach(function(y){
      var x=a.filter(function(z){return z.id===y.id;})[0];
      if(!x)ops.push({op:"add",path:path,v:y});else diff(x,y,path.concat({id:y.id}),ops);
    });
  }else if(a&&b&&typeof a==="object"&&typeof b==="object"&&name!=="boons"&&(!Array.isArray(b)||a.length===b.length)){
    Object.keys(b).forEach(function(k){diff(a[k],b[k],path.concat(Array.isArray(b)?+k:k),ops,k);});
  }else if(!same(a,b)){
    if(COUNTERS[name])ops.push({op:"inc",path:path,v:b-a});else ops.push({op:"set",path:path,v:b});
  }
}
function flush(){
  clearTimeout(timer);timer=null;
  S.heroes.forEach(function(p){
    if(!shadow[p.id]){shadow[p.id]=copy(p);send({do:"add",hero:p}).catch(function(){});return;}
    var ops=[];diff(shadow[p.id],p,[],ops);
    if(!ops.length)return;
    shadow[p.id]=copy(p);send({do:"edit",hero:p.id,ops:ops}).catch(function(){});
  });
}
function dirty(p){var ops=[];if(shadow[p.id])diff(shadow[p.id],p,[],ops);return ops.length>0;}
/* typing or an open menu on the sheet: hold other people's changes until it is closed */
function busy(){
  var a=document.activeElement;
  return S.tab==="sheet"&&(main.querySelector("details[open]")!==null||(main.contains(a)&&/INPUT|TEXTAREA|SELECT/.test(a.tagName)&&a.type!=="checkbox"));
}
function apply(){
  if(pending||timer||busy())return;
  var changed=false;
  if(ids){
    var before=S.heroes.length;
    S.heroes=S.heroes.filter(function(p){return ids.indexOf(p.id)>=0||dirty(p);});
    changed=before!==S.heroes.length;
  }
  Object.keys(incoming).forEach(function(id){
    var i=S.heroes.map(function(p){return p.id;}).indexOf(id);
    if(i>=0&&dirty(S.heroes[i]))return;
    var h=incoming[id];delete incoming[id];
    if(i>=0&&same(S.heroes[i],h))return;
    if(i>=0)S.heroes[i]=h;else S.heroes.push(h);
    shadow[id]=copy(h);changed=true;
  });
  if(!changed)return;
  if(!role)return;
  if(!isStw()&&!me()){draw();return;}
  refresh();
}
/* redraw only what moved, so the keyboard stays up while someone is typing */
function refresh(){
  var p=me(),next=JSON.stringify([S.view,S.heroes.map(function(h){return h.name;}),p&&[mod(p,"brain"),mod(p,"brawn"),p.weapons]]);
  if(S.tab==="sheet")drawSheet();
  var a=document.activeElement;
  if(next!==sig&&!(a&&(a.id==="say"||a.id==="who"))){sig=next;drawTop();drawComposer();}
}
function time(t){return new Date(t*1000).toLocaleTimeString([],{hour:"numeric",minute:"2-digit"});}
var syncing=false;
function sync(){
  if(syncing||!key)return Promise.resolve();
  syncing=true;
  var asked=rev,at=key;
  return call({do:"sync",rev:rev,msg:lastMsg}).then(function(j){
    syncing=false;offline=false;
    if(at!==key){sync();return;}
    var first=!role;role=j.role;if(j.playerKey)playerKey=j.playerKey;
    document.querySelector("header h1").textContent=j.name;document.title=j.name;
    if(rev!==asked)return;
    rev=j.rev;
    if(j.heroes){ids=j.ids;j.heroes.forEach(function(h){incoming[h.id]=h;});}
    var fresh=(j.messages||[]).filter(function(m){return m.id>lastMsg;});
    fresh.forEach(function(m){m.at=time(m.at);S.log.push(m);lastMsg=m.id;});
    if(first){if(role==="steward")S.view="steward";else if(S.view==="steward")S.view="";apply();draw();return;}
    apply();
    if(fresh.length&&S.tab==="table")drawLog(false);
  },function(e){syncing=false;if(at!==key)return;if(e.status===401||!offline)failed(e);offline=true;});
}
var poll=null;
function start(){stop();sync();poll=setInterval(function(){if(!document.hidden){if(timer)return;apply();sync();}},2000);}
function stop(){clearInterval(poll);}

/* ---------- the page's actions, pointed at the server ---------- */
save=function(){
  if(S.log.length>300)S.log=S.log.slice(-300);
  try{localStorage.setItem(prefs,JSON.stringify({view:S.view,tab:S.tab,mod:S.mod,priv:S.priv,draft:S.draft}));}catch(e){}
  clearTimeout(timer);timer=setTimeout(flush,400);
};
force=function(p,path){
  flush();
  var v=path.reduce(function(o,k){return o[k];},p);
  if(shadow[p.id])send({do:"edit",hero:p.id,ops:[{op:"set",path:path,v:v}]}).catch(function(){});
};
post=function(m){
  if(timer)flush();
  if(m.k==="sys"){send({do:"note",text:m.t,private:m.priv}).catch(function(){});return;}
  send({do:"say",by:S.view,text:m.t}).catch(function(){S.draft=m.t;var i=document.getElementById("say");if(i)i.value=m.t;});
};
function ask(body){
  if(timer)flush();
  return send(Object.assign({do:"roll",by:S.view,private:isStw()&&S.priv},body)).then(function(j){
    if(S.tab==="table")main.scrollTop=main.scrollHeight;return j.roll;
  });
}
d20=function(kind){
  ask({kind:"d20",adv:kind,mod:S.mod,smod:S.smod}).then(function(r){if(!isStw()&&r.keep>=19){S.crit=true;drawComposer();}},function(){});
};
damage=function(w){
  var crit=S.crit;S.crit=false;drawComposer();
  ask({kind:"damage",die:w.die,label:w.name,crit:crit}).catch(function(){S.crit=crit;drawComposer();});
};
free=function(n){ask({kind:"free",n:n}).catch(function(){});};
milestone=function(){flush();send({do:"milestone"}).then(function(){toast("Charges refilled.");},function(){});};

var baseTop=drawTop,baseDraw=draw;
drawTop=function(){
  if(role==="steward"){document.getElementById("who").replaceChildren(opt("steward","Steward","steward"));document.getElementById("tabSheet").textContent="Party";}
  else{
    document.getElementById("who").replaceChildren.apply(document.getElementById("who"),S.heroes.map(function(p){return opt(p.id,p.name||"Unnamed",S.view);}).concat(opt("new","New character",S.view)));
    document.getElementById("tabSheet").textContent="Sheet";
  }
  document.getElementById("tabTable").className=S.tab==="table"?"on":"";
  document.getElementById("tabSheet").className=S.tab==="sheet"?"on":"";
};
function newHero(){var p=hero({});S.heroes.push(p);S.view=p.id;S.tab="sheet";save();flush();draw();}
draw=function(){
  if(!role)return;
  if(role==="player"&&!me()){pick();return;}
  document.querySelector("nav").hidden=false;document.getElementById("who").hidden=false;
  if(S.tab!=="table")comp.hidden=true;
  baseDraw();
};
function screen(){
  document.querySelector("nav").hidden=true;document.getElementById("who").hidden=true;comp.hidden=true;
  var page=h("div",{class:"page"},Array.prototype.slice.call(arguments));
  main.replaceChildren(page);main.scrollTop=0;
}
/* first visit: which character is this phone? */
function pick(){
  screen(card("who are you?",
    S.heroes.map(function(p){return h("div",{class:"line"},btn(p.name||"Unnamed",function(){S.view=p.id;save();draw();}));}),
    h("div",{class:"line"},btn("New character",newHero,"solid"))));
}
document.getElementById("who").addEventListener("change",function(){if(this.value==="new")newHero();});

function link(k){return location.origin+location.pathname+"#join="+k;}
function copyRow(label,url){
  var box=h("input",{type:"text",value:url,readonly:"","aria-label":label,on:{focus:function(){this.select();}}});
  return h("div",{},h("span",{class:"lbl"},label),h("div",{class:"row"},h("div",{class:"grow"},box),btn("Copy",function(){
    navigator.clipboard.writeText(url).then(function(){toast("Copied.");},function(){box.focus();});
  })));
}
function gate(why){
  role="";
  document.querySelector("header h1").textContent="table room";
  screen(card("join a table",h("p",{},tie(why||"Open the invite link your Steward sent you."))),
    card("run the tables",h("p",{class:"muted"},tie("Make tables and invite links.")),h("div",{class:"line"},btn("Manage tables",function(){location.hash="tables";}))));
}
function showLinks(k){
  screen(card("invite links",h("p",{},tie("Save both now. The Steward link is not shown again.")),
    copyRow("Players",link(k.player)),copyRow("Steward",link(k.steward)),
    h("div",{class:"line"},btn("Open as Steward",function(){location.hash="join="+k.steward;},"solid")),
    h("div",{class:"line"},btn("Back to tables",function(){manage(password);}))));
}
var password="";
/* shown only to whoever signed in with the database password */
function changePassword(pass){
  var box=h("input",{type:"password",autocomplete:"off","aria-label":"New Steward password"});
  return card("steward password",h("p",{class:"muted"},tie("Set a new one if someone should no longer make tables. Use 8 or more characters.")),
    h("div",{class:"row"},h("div",{class:"grow"},lab("New Steward password",box)),btn("Save",function(){
      call({do:"password",password:pass,new:box.value}).then(function(){box.value="";toast("Steward password saved.");},refused);
    })));
}
function refused(e){toast(e.message||"No connection.");}
/* the list of tables, behind the database password */
function manage(pass){
  role="";
  document.querySelector("header h1").textContent="table room";
  if(!pass){
    var box=h("input",{type:"password",autocomplete:"off","aria-label":"Steward password"});
    var open=function(){var v=box.value;call({do:"tables",password:v}).then(function(){manage(v);},refused);};
    box.addEventListener("keydown",function(e){if(e.key==="Enter")open();});
    screen(card("your tables",h("p",{class:"muted"},tie("Type the Steward password chosen during setup.")),
      h("div",{class:"row"},h("div",{class:"grow"},lab("Steward password",box)),btn("Open",open,"solid"))));
    return;
  }
  password=pass;
  call({do:"tables",password:pass}).then(function(j){
    var name=h("input",{type:"text",maxlength:"60","aria-label":"New table name"});
    screen(card("new table",h("div",{class:"row"},h("div",{class:"grow"},lab("Table name",name)),btn("Make",function(){
        call({do:"create",password:pass,name:name.value}).then(showLinks,refused);
      },"solid"))),
      card("your tables",h("p",{class:"muted"},tie("New links replace a table\u2019s old ones. Characters and chat stay.")),
        j.tables.map(function(t){
          var armed=false,b=btn("New links",function(){
            if(!armed){armed=true;b.textContent="Tap again";return;}
            call({do:"links",password:pass,table:t.id}).then(showLinks,refused);
          },"fix");
          return h("div",{class:"line",style:"align-items:center"},h("div",{class:"grow",style:"flex:1;min-width:0;overflow-wrap:anywhere"},t.name),b);
        })),
      j.owner?changePassword(pass):[]);
  },refused);
}
footer=function(){
  return h("div",{},card("invite players",copyRow("Players’ link",link(playerKey))),
    h("div",{class:"line"},btn("Manage tables",function(){location.hash="tables";})));
};
heroTools=function(p){
  var armed=false,b=btn("Remove character",function(){
    if(!armed){armed=true;b.textContent="Tap again to remove";return;}
    flush();send({do:"remove",hero:p.id}).catch(function(){});
    delete shadow[p.id];S.heroes.splice(S.heroes.indexOf(p),1);drawSheet();
  });
  return h("div",{class:"line",style:"margin:6px 0 0"},b);
};

function begin(){
  stop();
  if(timer)flush();
  if(location.hash==="#tables"){key="";manage(password);return;}
  var m=/^#join=([a-f0-9]{32})$/.exec(location.hash),pref={};
  /* the key stays in the address, so a Home Screen icon keeps it */
  key=m?m[1]:"";
  if(!key){try{key=localStorage.getItem(PREF+"-key")||"";}catch(e){}if(key)history.replaceState(null,"","#join="+key);}
  else{try{localStorage.setItem(PREF+"-key",key);}catch(e){}}
  /* each table remembers its own character and tab on this device */
  prefs=PREF+"-"+key.slice(0,8);
  try{pref=JSON.parse(localStorage.getItem(prefs))||{};}catch(e){}
  S={heroes:[],view:pref.view||"",tab:pref.tab||"table",mod:pref.mod||"brain",crit:false,priv:!!pref.priv,smod:0,draft:pref.draft||"",log:[]};
  role="";rev=0;lastMsg=0;shadow={};incoming={};ids=null;playerKey="";open={};
  if(key){start();return;}
  gate();
  /* a fresh upload has nothing to join yet */
  call({do:"sync"}).catch(function(e){if(e.status===503)location.href="setup.php";});
}
window.addEventListener("hashchange",begin);
document.addEventListener("visibilitychange",function(){if(document.hidden)flush();else sync();});
begin();
})();
