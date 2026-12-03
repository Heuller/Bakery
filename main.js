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

/* Gallery and real bench video — pause and reduced-motion preference. */
(() => {
 const hero=document.querySelector(".hero");
 const mq=matchMedia("(prefers-reduced-motion: reduce)");
 const img=hero.querySelector(".hero-result img"),ui=hero.querySelector(".hero-gallery-ui");
 const items=[["croissant-miolo.webp","Corte de croissant mostrando a laminação"],["croissant-listrado.webp","Croissant listrado"],["macaron-gatinhos.webp","Macarons decorados como gatinhos"],["torta-frutas.webp","Torta de frutas"]];
 let index=0,timer=0,paused=mq.matches,visible=true,loaded=false;
 const toggle=ui.querySelector(".hero-gallery-toggle"),count=ui.querySelector(".hero-gallery-count");
 const step=async n=>{const next=(index+n+items.length)%items.length;const url="assets/img/"+items[next][0];const image=new Image();image.src=url;try{await image.decode()}catch{return}index=next;img.src=url;img.alt=items[next][1];count.textContent=(index+1)+" / "+items.length;};
 const sync=()=>{clearInterval(timer);toggle.textContent=paused?"Retomar":"Pausar";toggle.setAttribute("aria-label",paused?"Retomar galeria":"Pausar galeria");if(!paused&&visible&&!document.hidden&&loaded)timer=setInterval(()=>step(1),4500)};
 ui.hidden=false;
 ui.querySelector(".hero-prev").onclick=()=>{paused=true;sync();step(-1)};
 ui.querySelector(".hero-next").onclick=()=>{paused=true;sync();step(1)};
 toggle.onclick=()=>{paused=!paused;sync()};
 const v=hero.querySelector(".hero-video"),start=hero.querySelector(".hero-video-start");start.hidden=false;
 const play=()=>{if(!v.querySelector("source").src){v.querySelector("source").src=v.querySelector("source").dataset.src;v.load()}v.hidden=false;start.hidden=true;v.play().catch(()=>{v.hidden=true;start.hidden=false})};
 start.onclick=play;
 const watch=new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();if(!visible)v.pause()},{threshold:.15});watch.observe(hero);
 document.addEventListener("visibilitychange",()=>{sync();if(document.hidden)v.pause()});
 mq.addEventListener("change",()=>{if(mq.matches){paused=true;v.pause()}sync()});
 const ready=()=>{loaded=true;sync()};if(document.readyState==="complete")ready();else window.addEventListener("load",ready,{once:true});sync();
})();
