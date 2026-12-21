(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function(s,r){return (r||document).querySelector(s)};
  var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};

  if (window.lucide) lucide.createIcons();

  // Hero headline word reveal
  var h1 = $('.split');
  if (h1 && !reduce){
    var words = h1.textContent.trim().split(/\s+/);
    h1.innerHTML = words.map(function(w,i){return '<span class="w"><span style="--k:'+i+'">'+w+'</span></span>'}).join(' ');
  }

  // Scroll reveals with stagger among siblings
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){
      if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); }
    });
  },{threshold:.15,rootMargin:'0px 0px -6% 0px'});
  $$('.reveal').forEach(function(el,i){
    var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
    el.style.setProperty('--sd', Math.min(sib,6)*70+'ms');
    io.observe(el);
  });
  $$('[data-flow]').forEach(function(f){io.observe(f)});

  // Animated counters
  var cio = new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(!e.isIntersecting) return; cio.unobserve(e.target);
      var el=e.target, to=parseFloat(el.dataset.count), d=parseInt(el.dataset.dec||0,10), suf=el.dataset.suffix||'';
      if(reduce){el.textContent=to.toFixed(d)+suf;return}
      var t0=performance.now();
      (function step(t){var p=Math.min((t-t0)/1200,1), v=to*(1-Math.pow(1-p,3));
        el.textContent=v.toFixed(d)+suf; if(p<1) requestAnimationFrame(step)})(t0);
    });
  },{threshold:.6});
  $$('[data-count]').forEach(function(el){cio.observe(el)});

  // Nav: sticky style, mobile menu, active link
  var nav=$('#nav'), burger=$('.burger'), menu=$('#menu');
  function closeMenu(){menu.classList.remove('open');burger.setAttribute('aria-expanded','false');burger.setAttribute('aria-label','Open menu');document.body.style.overflow=''}
  burger.addEventListener('click',function(){
    var open=!menu.classList.contains('open');
    menu.classList.toggle('open',open);burger.setAttribute('aria-expanded',open);
    burger.setAttribute('aria-label',open?'Close menu':'Open menu');
    document.body.style.overflow=open?'hidden':'';
  });
  $$('.menu a').forEach(function(a){a.addEventListener('click',closeMenu)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeMenu()});
  var links=$$('.menu a[href^="#"]').filter(function(a){return a.getAttribute('href')!=='#contact'||true});
  var sio=new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(e.isIntersecting){
        var id=e.target.id; if(id==='future'||id==='approach'&&false) return;
        links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+id)});
      }
    });
  },{rootMargin:'-45% 0px -50% 0px'});
  $$('main section[id]').forEach(function(s){sio.observe(s)});

  // Scroll: progress bar, back-to-top, timeline rail, parallax (one rAF loop)
  var bar=$('.progress i'), top=$('.totop'), rail=$('.rail i'), tl=$('.tl'), par=$$('[data-speed]'), ticking=false;
  function onScroll(){
    var y=window.scrollY, max=document.documentElement.scrollHeight-innerHeight;
    bar.style.transform='scaleX('+(max>0?y/max:0)+')';
    nav.classList.toggle('stuck',y>20);
    top.classList.toggle('show',y>innerHeight*.8);
    if(tl&&rail){var r=tl.getBoundingClientRect(), p=(innerHeight*.6-r.top)/r.height;
      rail.style.transform='scaleY('+Math.max(0,Math.min(1,p))+')'}
    if(!reduce) par.forEach(function(el){
      var r=el.parentElement.getBoundingClientRect();
      if(r.bottom>0&&r.top<innerHeight) el.style.transform='translate3d(0,'+((r.top)*parseFloat(el.dataset.speed)).toFixed(1)+'px,0)';
    });
    ticking=false;
  }
  addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});
  addEventListener('resize',onScroll); onScroll();
  top.addEventListener('click',function(){scrollTo({top:0,behavior:reduce?'auto':'smooth'})});

  // Timeline accordions
  $$('.co-head').forEach(function(b){
    b.addEventListener('click',function(){
      var open=b.getAttribute('aria-expanded')==='true';
      b.setAttribute('aria-expanded',!open);
    });
  });

  // Flow steps: tap to explain; first one open on desktop-size screens
  $$('[data-flow] button').forEach(function(b){
    b.addEventListener('click',function(){
      var flow=b.closest('[data-flow]'), was=b.getAttribute('aria-expanded')==='true';
      $$('button',flow).forEach(function(x){x.setAttribute('aria-expanded','false')});
      b.setAttribute('aria-expanded',!was);
    });
  });
  $$('[data-flow]').forEach(function(f){
    if(reduce) return; var btns=$$('button',f), i=0, timer, hovering=false;
    f.addEventListener('pointerenter',function(){hovering=true});
    f.addEventListener('pointerleave',function(){hovering=false});
    var fio=new IntersectionObserver(function(es){
      es.forEach(function(e){
        if(e.isIntersecting){
          if(timer) return;
          timer=setInterval(function(){
            if(hovering||btns.some(function(b){return b===document.activeElement})) return;
            btns.forEach(function(b){b.setAttribute('aria-expanded','false')});
            btns[i%btns.length].setAttribute('aria-expanded','true'); i++;
          },2200);
        } else {clearInterval(timer);timer=null}
      });
    },{threshold:.3});
    fio.observe(f);
  });

  // Project filters
  var fb=$$('.filters button'), cards=$$('.proj');
  fb.forEach(function(b){
    b.addEventListener('click',function(){
      fb.forEach(function(x){x.classList.remove('on');x.setAttribute('aria-selected','false')});
      b.classList.add('on');b.setAttribute('aria-selected','true');
      var f=b.dataset.f;
      cards.forEach(function(c){
        var show=f==='all'||c.dataset.c===f;
        c.classList.toggle('hide',!show);
        if(show){c.classList.remove('in');void c.offsetWidth;c.classList.add('in')}
      });
    });
  });

  // Mouse-following light + custom cursor (desktop only)
  var fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
  if(fine&&!reduce){
    var spot=$('.spot'), cur=$('.cursor'), tx=0,ty=0,cx=0,cy=0,mx=innerWidth/2,my=innerHeight/3;
    document.body.classList.add('has-cursor');
    addEventListener('pointermove',function(e){tx=e.clientX;ty=e.clientY;mx=e.clientX;my=e.clientY},{passive:true});
    (function loop(){
      cx+=(tx-cx)*.2;cy+=(ty-cy)*.2;
      cur.style.transform='translate3d('+cx+'px,'+cy+'px,0)';
      spot.style.setProperty('--mx',mx+'px');spot.style.setProperty('--my',my+'px');
      requestAnimationFrame(loop);
    })();
    document.addEventListener('pointerover',function(e){
      cur.classList.toggle('big',!!e.target.closest('a,button,.proj,.mini,input,textarea'));
    });
  }

  // Contact form: Django sends mail if configured, else falls back to mailto
  var form=$('#cform');
  if(form){
    form.addEventListener('submit',function(ev){
      ev.preventDefault();
      var st=$('.status',form), btn=$('button[type=submit]',form), fd=new FormData(form);
      st.className='status';st.textContent='Sending...';btn.disabled=true;
      fetch(form.action,{method:'POST',body:fd,headers:{'X-Requested-With':'XMLHttpRequest'}})
        .then(function(r){return r.json().then(function(j){return {s:r.status,j:j}})})
        .then(function(res){
          if(res.j.ok){st.className='status ok';st.textContent='Thanks, your message is on its way.';form.reset()}
          else if(res.j.fallback){
            var to=form.dataset.mailto, body=fd.get('message')+'\n\n'+fd.get('name')+' ('+fd.get('email')+')';
            st.className='status ok';st.textContent='Opening your email app to send this message.';
            location.href='mailto:'+to+'?subject='+encodeURIComponent('Portfolio message from '+fd.get('name'))+'&body='+encodeURIComponent(body);
          } else {st.className='status err';st.textContent=res.j.error||'Something went wrong. Please try again.'}
        })
        .catch(function(){st.className='status err';st.textContent='Network problem. Please check your connection and try again.'})
        .finally(function(){btn.disabled=false});
    });
  }
})();
