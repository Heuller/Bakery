/* Um Gole de Gabi · JavaScript puro, sem dependências.
   Faz uma coisa só: o seletor "Eu quero:" do contato, que monta a mensagem de WhatsApp. */

/* Número da Gabi com DDI e DDD, só dígitos. Exemplo: "5516999999999".
   Número da Gabi (16) 99123-1992, informado pelo Richard em 23/11. */
const WHATSAPP_NUMBER = "5516991231992";

/* Textos das mensagens. Para mudar o que sai pronto no WhatsApp, edite aqui. */
const MESSAGES = {
  consultoria: "Olá, Gabi! Tenho um restaurante (ou cafeteria) e gostaria de conversar sobre uma consultoria de cozinha: receitas de panificação e confeitaria e orientação técnica para a minha equipe.",
  treinamento: "Olá, Gabi! Gostaria de saber como funciona o treinamento de panificação e confeitaria para a equipe de cozinha do meu restaurante.",
  aula: "Olá, Gabi! Quero saber mais sobre as aulas particulares de panificação e confeitaria.",
  geral: "Olá, Gabi! Vi o seu site e gostaria de conversar.",
};

const goals = [...document.querySelectorAll(".goal")];
const preview = document.getElementById("preview");
const go = document.getElementById("wa-go");

function show(key) {
  const text = MESSAGES[key] || MESSAGES.geral;
  preview.textContent = text;
  go.href = "https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(text);
  goals.forEach((g) => g.setAttribute("aria-pressed", String(g.dataset.goal === key)));
}

goals.forEach((g) => g.addEventListener("click", () => show(g.dataset.goal)));

/* Os botões dos cartões e do hero levam ao contato já com a opção marcada. */
document.querySelectorAll("a[data-goal]").forEach((a) =>
  a.addEventListener("click", () => show(a.dataset.goal))
);

show("consultoria");



/* Preferência global persistente; controle único no rodapé. */
(() => {
 const root=document.documentElement,hero=document.querySelector(".pop-bench");
 const layers=[...hero.querySelectorAll(".hero-slide")],video=hero.querySelector(".hero-video"),source=video.querySelector("source");
 const control=document.querySelector(".site-motion-toggle"),label=control.querySelector("span");
 const preference=matchMedia("(prefers-reduced-motion: reduce)");
 const items=[["torta-frutas.webp","Torta com morangos, cerejas e mirtilos em prato rosa"],["croissant-listrado.webp","Croissant com listras vermelhas e massa dourada"],["pavlova.webp","Pavlova com morango, amora e mirtilo"],["bolo-flor.webp","Bolo com cobertura clara, mirtilos e flor roxa"]];
 let saved=null;try{saved=localStorage.getItem("bakery-motion")}catch{}
 let paused=preference.matches||saved==="paused",visible=false,videoVisible=false,loaded=false,active=0,index=0,timer=0,busy=false,revision=0,videoRequest=0;
 const allowed=()=>loaded&&visible&&!document.hidden&&!paused;
 const videoAllowed=()=>loaded&&videoVisible&&!document.hidden&&!paused;
 const schedule=()=>{clearTimeout(timer);if(allowed()&&!busy)timer=setTimeout(next,5500)};
 const syncVideo=()=>{
  const request=++videoRequest;
  if(!videoAllowed()){video.pause();return}
  const start=()=>{
   if(request!==videoRequest||!videoAllowed())return;
   if(!source.getAttribute("src")){source.src=source.dataset.src;video.load()}
   video.play().catch(()=>video.classList.remove("is-playing"));
  };
  if(source.getAttribute("src"))start();
  else if("requestIdleCallback" in window)requestIdleCallback(start,{timeout:1500});
  else setTimeout(start,400);
 };
 const sync=()=>{
  revision++;
  root.dataset.motion=paused?"paused":"running";
  control.setAttribute("aria-pressed",String(paused));
  label.textContent=paused?"Retomar movimentos":"Reduzir movimentos";
  schedule();syncVideo();
 };
 async function next(){
  if(!allowed()||busy)return;
  busy=true;
  const token=revision,idx=(index+1)%items.length,other=1-active;
  const [name,alt]=items[idx],layer=layers[other],outgoing=layers[active];
  try{
   layer.src="assets/img/"+name;await layer.decode();
   if(token!==revision||!allowed())return;
   layer.classList.add("is-entering");
   // A imagem anterior fica totalmente opaca por trás da nova: sem clarão de fundo.
   await new Promise(resolve=>setTimeout(resolve,preference.matches?0:1000));
   if(token!==revision||!allowed()){layer.classList.remove("is-entering");return}
   layer.alt=alt;layer.removeAttribute("aria-hidden");
   outgoing.alt="";outgoing.setAttribute("aria-hidden","true");
   layer.classList.add("is-active");layer.classList.remove("is-entering");
   outgoing.classList.remove("is-active");active=other;index=idx;
  }catch{layer.classList.remove("is-entering")}
  finally{busy=false;schedule()}
 }
 video.muted=true;
 video.addEventListener("playing",()=>video.classList.add("is-playing"));
 video.addEventListener("error",()=>video.classList.remove("is-playing"));
 control.hidden=false;document.querySelector(".skip-motion").hidden=false;
 control.addEventListener("click",()=>{paused=!paused;saved=paused?"paused":"running";try{localStorage.setItem("bakery-motion",saved)}catch{}sync()});
 preference.addEventListener("change",e=>{paused=e.matches||saved==="paused";sync()});
 document.addEventListener("visibilitychange",sync);
 new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync()},{threshold:.1}).observe(hero.querySelector(".hero-result"));
 new IntersectionObserver(entries=>{videoVisible=entries[0].isIntersecting;syncVideo()},{threshold:.15}).observe(hero.querySelector(".hero-process"));
 const ready=()=>{loaded=true;sync()};
 if(document.readyState==="complete")ready();else window.addEventListener("load",ready,{once:true});
 sync();
})();

/* Fechar o menu móvel quando o visitante escolher um destino. */
document.querySelectorAll(".nav-mobile nav a").forEach(a=>a.addEventListener("click",()=>a.closest("details").removeAttribute("open")));

/* Repertório técnico: filtros, divulgação progressiva e ampliação nativa. */
(() => {
 const section=document.querySelector(".pop-repertoire");
 if(!section)return;
 const cards=[...section.querySelectorAll(".rep-item")];
 const filters=[...section.querySelectorAll("[data-filter]")];
 const count=section.querySelector(".rep-count"),more=section.querySelector(".rep-more");
 const dialog=section.querySelector(".rep-dialog");
 const full=dialog.querySelector(".rep-dialog-image"),title=dialog.querySelector("#rep-dialog-title"),tech=dialog.querySelector(".rep-dialog-tech");
 const prev=dialog.querySelector(".rep-prev"),next=dialog.querySelector(".rep-next"),position=dialog.querySelector(".rep-position");
 let category="todos",expanded=false,current=0,visible=[],returnFocus=null;
 const render=()=>{
  const matches=cards.filter(card=>category==="todos"||card.dataset.category===category);
  visible=category==="todos"&&!expanded?matches.slice(0,8):matches;
  cards.forEach(card=>card.hidden=!visible.includes(card));
  filters.forEach(button=>button.setAttribute("aria-pressed",String(button.dataset.filter===category)));
  count.textContent=visible.length===matches.length?matches.length+" produções":visible.length+" de "+matches.length+" produções";
  more.hidden=category!=="todos"||expanded||matches.length<=8;
 };
 filters.forEach(button=>button.addEventListener("click",()=>{category=button.dataset.filter;expanded=false;render()}));
 more.addEventListener("click",()=>{expanded=true;render();visible[8]?.querySelector("a").focus()});
 const updateDialog=()=>{
  const card=visible[current],img=card.querySelector("img");
  full.src=card.querySelector("a").href;full.alt=img.alt;
  title.textContent=card.querySelector(".rep-name").textContent;tech.textContent=card.querySelector(".rep-tech").textContent;
  position.textContent=(current+1)+" de "+visible.length;
  prev.disabled=current===0;next.disabled=current===visible.length-1;
 };
 if(typeof dialog.showModal==="function"){
  cards.forEach(card=>{const a=card.querySelector("a");a.addEventListener("click",event=>{
    if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey||event.button!==0)return;
    event.preventDefault();current=visible.indexOf(card);returnFocus=a;updateDialog();dialog.showModal();
  })});
  dialog.querySelector(".rep-close").addEventListener("click",()=>dialog.close());
  prev.addEventListener("click",()=>{if(current>0){current--;updateDialog();if(prev.disabled)next.focus()}});
  next.addEventListener("click",()=>{if(current<visible.length-1){current++;updateDialog();if(next.disabled)prev.focus()}});
  dialog.addEventListener("close",()=>{full.removeAttribute("src");returnFocus?.focus()});
 }
 section.querySelector(".rep-tools").hidden=false;render();
})();

/* Sprint 5.5 — YouTube sob demanda, sem autoplay até solicitação do visitante. */
(() => {
 const stage=document.querySelector(".press-video-stage"),link=stage?.querySelector(".press-video-play");
 if(!stage||!link)return;
 const thumb=link.querySelector("img");
 const hideBroken=()=>{thumb.hidden=true;thumb.style.display="none"};
 if(thumb.complete&&!thumb.naturalWidth)hideBroken();
 else thumb.addEventListener("error",hideBroken,{once:true});
 link.addEventListener("click",event=>{
  if(event.button!==0||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
  event.preventDefault();
  const frame=document.createElement("iframe");
  frame.title="Salada de repolho com Chef Gabriela Salomão — Delícias da Eleni";
  frame.src="https://www.youtube-nocookie.com/embed/T6x08TVA53w?autoplay=1&playsinline=1&rel=0";
  frame.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";
  frame.allowFullscreen=true;
  frame.referrerPolicy="strict-origin-when-cross-origin";
  stage.replaceChildren(frame);
  frame.focus();
 },{once:false});
})();
