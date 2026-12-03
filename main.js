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


/* Galeria editorial e vídeo silencioso em loop; controle único para os dois. */
(() => {
 const hero=document.querySelector(".hero-exp-ab");
 const gallery=hero.querySelector(".hero-gallery");
 const layers=[...gallery.querySelectorAll(".hero-slide")];
 const video=hero.querySelector(".hero-video");
 const source=video.querySelector("source");
 const control=hero.querySelector(".hero-motion-toggle");
 const label=control.querySelector("span");
 const preference=matchMedia("(prefers-reduced-motion: reduce)");
 const items=[
  ["torta-frutas.webp","Torta com morangos, cerejas e mirtilos em prato rosa"],
  ["croissant-listrado.webp","Croissant com listras vermelhas e massa dourada"],
  ["pavlova.webp","Pavlova com morango, amora e mirtilo"],
  ["bolo-flor.webp","Bolo com cobertura clara, mirtilos e flor roxa"]
 ];
 let active=0,index=0,timer=0,paused=preference.matches,visible=false,loaded=false,busy=false,revision=0;
 const allowed=()=>loaded&&visible&&!document.hidden&&!paused;
 const sync=()=>{
  clearTimeout(timer);revision++;
  control.setAttribute("aria-pressed",String(paused));
  label.textContent=paused?"Retomar movimento":"Pausar movimento";
  if(!allowed()){video.pause();return}
  timer=setTimeout(next,5500);
  if(!source.getAttribute("src")){source.src=source.dataset.src;video.load()}
  video.play().catch(()=>{video.classList.remove("is-playing")});
 };
 async function next(){
  if(!allowed()||busy)return;
  busy=true;
  const token=revision,idx=(index+1)%items.length,other=1-active;
  const [name,alt]=items[idx],layer=layers[other];
  layer.src="assets/img/"+name;
  try{
   await layer.decode();
   if(token!==revision||!allowed())return;
   layer.alt=alt;layer.removeAttribute("aria-hidden");
   layers[active].alt="";layers[active].setAttribute("aria-hidden","true");
   layer.classList.add("is-active");layers[active].classList.remove("is-active");
   active=other;index=idx;
  }catch{/* preservar o quadro visível se a próxima foto falhar */}
  finally{busy=false;if(allowed()){clearTimeout(timer);timer=setTimeout(next,5500)}}
 }
 video.muted=true;
 video.addEventListener("playing",()=>video.classList.add("is-playing"));
 video.addEventListener("error",()=>video.classList.remove("is-playing"));
 control.hidden=false;
 control.addEventListener("click",()=>{paused=!paused;sync()});
 preference.addEventListener("change",e=>{paused=e.matches;sync()});
 document.addEventListener("visibilitychange",sync);
 const observer=new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync()},{threshold:.1});
 observer.observe(hero.querySelector(".hero-visual"));
 const ready=()=>{loaded=true;sync()};
 if(document.readyState==="complete")ready();else window.addEventListener("load",ready,{once:true});
 sync();
})();
