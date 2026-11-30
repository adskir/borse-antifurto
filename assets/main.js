(function(){
  /* menu mobile */
  var b=document.getElementById('burger'),n=document.getElementById('nav'),top=document.getElementById('top');
  function setMenu(o){n.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Chiudi il menu':'Apri il menu');document.body.classList.toggle('menu-open',o);if(o)document.documentElement.style.setProperty('--top-h',top.offsetHeight+'px')}
  if(b&&n){
    b.addEventListener('click',function(){setMenu(!n.classList.contains('open'))});
    n.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
    document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&n.classList.contains('open')){setMenu(false);b.focus()}});
  }
  /* menu servizi desktop: si chiude cliccando fuori */
  document.addEventListener('click',function(ev){document.querySelectorAll('.nav details[open]').forEach(function(d){if(!d.contains(ev.target))d.removeAttribute('open')})});

  /* auto da toccare (home) */
  var fd=document.getElementById('finderData');
  if(fd){
    var data=JSON.parse(fd.textContent),hs=document.querySelectorAll('#finder .hs');
    var z=document.getElementById('fZone'),t=document.getElementById('fTitle'),p=document.getElementById('fText'),l=document.getElementById('fLinks');
    function pick(id){
      var d=data[id];if(!d)return;
      hs.forEach(function(h){h.classList.toggle('on',h.dataset.z===id)});
      z.textContent=d.zone;t.textContent=d.title;p.textContent=d.text;
      l.innerHTML='';
      d.links.forEach(function(k){var li=document.createElement('li'),a=document.createElement('a'),s=document.createElement('span');a.href=k.href;a.textContent=k.name;s.textContent=k.short;a.appendChild(s);li.appendChild(a);l.appendChild(li)});
    }
    hs.forEach(function(h){
      h.addEventListener('click',function(){pick(h.dataset.z)});
      h.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();pick(h.dataset.z)}});
    });
    pick('cofano');
  }

  /* simulatore oscuramento */
  var st=document.getElementById('tintStage');
  if(st){
    var val=document.getElementById('vltVal'),txt=document.getElementById('vltTxt'),bs=document.querySelectorAll('.tint-ctrl button');
    bs.forEach(function(btn){btn.addEventListener('click',function(){
      bs.forEach(function(x){x.setAttribute('aria-checked','false')});
      btn.setAttribute('aria-checked','true');
      st.style.setProperty('--vlt',btn.dataset.v);val.textContent=btn.textContent;txt.textContent=btn.dataset.t;
    })});
  }

  /* modulo preventivo */
  var f=document.getElementById('quote');
  if(f){
    var q=new URLSearchParams(location.search).get('s'),sel=document.getElementById('q-svc');
    if(q&&sel.querySelector('option[value="'+q+'"]'))sel.value=q;
    var out=document.getElementById('q-status');
    f.addEventListener('submit',function(ev){
      ev.preventDefault();var btn=f.querySelector('button[type=submit]');btn.disabled=true;btn.textContent='Invio…';
      fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}})
        .then(function(r){if(!r.ok)throw 0;f.reset();out.textContent='Richiesta inviata. Ti rispondiamo il prima possibile.';out.style.color='#7ee2a8'})
        .catch(function(){out.textContent='La richiesta non è partita. Riprova o scrivici su WhatsApp.';out.style.color='#ff9a76'})
        .then(function(){btn.disabled=false;btn.textContent='Invia la richiesta'});
    });
  }

  /* avviso cookie (solo informativo) */
  var c=document.getElementById('cookie'),seen=null;
  try{seen=localStorage.getItem('bcc-cookie-ok')}catch(e){}
  if(c&&!seen)c.classList.add('show');
  var ok=document.getElementById('cookie-ok');
  if(ok)ok.addEventListener('click',function(){try{localStorage.setItem('bcc-cookie-ok','1')}catch(e){}c.classList.remove('show')});
})();
