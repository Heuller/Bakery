# Bakery — Ateliê Web / Oficina criativa
Revisão 0.1 · 03/12/2026 · base 059ec0aac2f41d7bdc24027c15dea26f51eede6b

## Decisões vigentes
- Direção C (Oficina criativa) aprovada pelo responsável. Profissional, processo e resultado; modularidade assimétrica e fotografia real. Azul #243B83, amarelo #F8D96D, rosa #F5D9DC, papel #F9F5EE e tinta #27211E são **alvos provisórios**, não tokens aprovados pixel a pixel. Space Grotesk como hipótese a testar, com fallback.
- Preservar HTML/CSS/JS puro, marca Um Gole de Gabi, primeira pessoa, consultoria primeiro, treinamento e aulas com relevância equivalente, sem promessas financeiras. Não publicar sem autorização.
- Preservar foto das rosquinhas, acervo de produções reais e jornada de contato por objetivo. Referências a gatos/Bloody Mary somente visuais.
- Nova arquitetura proposta: hero, serviços, repertório, sobre/formação, Que Seja Doce, método, contato.
- Seção Que Seja Doce: duas fotos enviadas pelo responsável na conversa, não inseridas até verificar autoria, crédito e autorização comercial. Priorizar a vitória no desafio peruano (não afirmar vitória na temporada); revisar sobreposição de legenda em mobile e destaque editorial. Prévia C.1 não aprovada individualmente, apenas direção C.
- Fontes editoriais fornecidas: https://sampi.net.br/franca/noticias/1710647/local/2022/05/gabriela-salomao-vence-o-desafio-que-seja-doce-na-teve-com-culinaria-peruana ; https://revistamarieclaire.globo.com/Lifestyle/Receitas/noticia/2022/05/que-seja-doce-aprenda-fazer-uma-releitura-do-suspiro-limeno.html ; https://receitas.globo.com/receitas-da-tv/que-seja-doce/releitura-de-suspiro-limeno-gnt.ghtml . Conferir direitos e fatos antes de publicar. Créditos não confirmados.
- Prévia para aprovação sempre com PNG desktop e mobile, não apenas HTML.
## Baseline e pendências
- Main: 059ec0aac2f41d7bdc24027c15dea26f51eede6b; HTML estático, CSS e JS sem build; 35 WebP, 2 vídeos otimizados. README histórico permanece. WhatsApp configurado em main.js (não reproduzir número nos relatórios); documentação antiga diz pendente. Validação do link sem envio.
- Sem domínio confirmado; apenas servidor local do candidato no CI. Não alegar auditoria de produção.
- Revisar texto com Gabriela, modalidade de aulas, direitos das imagens/vídeos, OG image, navegação mobile, controle de movimento, acessibilidade e desempenho.
- Hipóteses da leitura estática: overflow oculto na raiz pode mascarar clipping; menu mobile reduzido a CTA; mensagem geral não possui opção própria no seletor. Verificar com browser, não tratar hipótese como falha confirmada.
## Plano
0: branch, baseline, QA e documentação. 1: sistema visual/navegação. 2: hero. 3: serviços. 4: repertório/vídeos. 5: trajetória, imprensa. 6: método/contato. 7: acessibilidade, responsividade e desempenho. 8: homologação/release somente autorizado.
## Gates
Baseline: capturas abertas, resultados do Chromium, axe e Lighthouse registrados; falhas iniciais alimentam backlog, não são mascaradas. Cada sprint visual: prévias desktop/mobile, diferença intencional, teste de reflow 320px, estados/foco, contraste, movimento reduzido, links; nada de envio real. Aprovação visual não equivale a merge. Reversão: abandonar branch sem alterar main; após futuro release, revert do commit aprovado.


## Baseline executado — 03/12/2026
Run 47106357457: https://github.com/Heuller/Bakery/actions/runs/47106357457 . Artefato 15721175729. SHA QA 2a44a9b7ad26e3c502fd006d9488a455f79fb9e8; site original sem alterações. Chromium: 15/17 perfis pass, dois fail (390 e 1440), ambos exclusivamente por axe color-contrast (um nó serious em cada viewport); demais checks geométricos, âncoras, imagens e JS/HTTP passaram. Axe: 26 regras pass, 1 incomplete, 1 violação. Lighthouse confirmou o seletor .contact-l > p.eyebrow: amarelo #FFD23F sobre #C8281C, 3,85:1, requisito 4,5:1 para 13px. Correção localizada na branch: var(--paper) no rótulo, mantendo cores restantes. Não desabilitar regras. Jornada: 12 casos passaram em 390/1440, sem enviar mensagens. Capturas desktop e mobile iniciais e full desktop inspecionadas: título/ornamento ocupam primeira dobra; foto da profissional fica abaixo da primeira dobra a 390px; navegação mobile limita-se a CTA. Priorizar reorganização no hero e navegação.
Lighthouse 12.8.2 (laboratório): mobile mediana 3 amostras performance 87, acessibilidade 96, boas práticas/SEO 100, LCP 3195,5ms, CLS 0,0128, TBT 0ms; desktop 1 amostra performance 90, acessibilidade 96, boas práticas/SEO 100, LCP 765,9ms, CLS 0,1905, TBT 0ms. LCP mobile e CLS desktop merecem investigação. Não são métricas de campo. Sem domínio confirmado, sem testes em dispositivo físico, sem certificação WCAG. A aprovação da correção depende da próxima execução.

## Sprint 0 — validação da correção
Run 47109166004 no SHA 20f6443cc7b9e0ac1f9edd91d79c5d634f91f29f: sucesso em todas as etapas, 17/17 perfis. Lighthouse: mediana mobile desempenho 99, acessibilidade 100, LCP 1,952s, CLS 0,0128; desktop desempenho 88, acessibilidade 100, LCP 0,485s, CLS 0,239. Variação de laboratório, não atribuir ganho de performance à troca de cor. CLS desktop permanece em investigação.

## Sprint 1 — sistema visual e navegação (candidato)
Introduz tokens --oc-* de Oficina Criativa sem trocar os tokens legados das seções ainda não migradas. Space Grotesk para títulos da nova identidade, DM Sans para leitura, fallback de sistema. Cabeçalho em papel com marca tipográfica e ação azul, menu desktop completo e disclosure HTML nativo mobile; mantém CTA visível, sem dependência de JS. Meta theme-color atualizado. Sem alteração de conteúdo/hero/rodapé, sem novos ativos ou publicação. Cores provisórias e marca tipográfica aguardam inspeção/aprovação. Prévia em JPEG clicável, além de capturas PNG no artefato. QA: checar menu fechado/aberto, operação por teclado, links e fallback sem JS, reflow, contraste e regressões. Próximo passo: Sprint 2 (hero) após avaliação do candidato.

## Sprint 1 — aceite para prosseguir
Run 47110095464 aprovado; Vercel preview READY em 29528f4, usuário autorizou prosseguir. Ambiente principal main preservado. Prévia protegida por SSO; URL de branch confirmada: https://umgoledegabi-git-atelie-oficina-criativa-heullers-projects.vercel.app .

## Sprint 2 — Hero Oficina Criativa (candidato)
Escopo: primeira dobra e faixa imediatamente seguinte; demais seções/cabeçalho preservados. Grade azul com título original, retrato de rosquinhas e fotos reais de croissant-miolo e massa-esticada, com legendas. Texto e dois CTAs originais preservados; mobile ordena título, mosaico, descrição e ações para mostrar a profissional cedo. Faixa animada substituída por credenciais estáticas, vitória qualificada como desafio peruano com base nas fontes fornecidas, sem uso de fotos do programa nesta sprint. Sem mudança de JS ou novas dependências. Dimensões e crops provisórios até inspeção. Testes adicionados: título, três imagens carregadas, presença do retrato acima da dobra em 390, CTA secundário e primário. Validar contraste, foco, reflow, fontes, CLS, diferenças fora do escopo. Não publicar em produção.

## Sprint 2.1 — experimento Identidade gráfica em movimento
Base 863e9ff822f899c8359e826dd0cf9a45f083918f. Variante isolada para avaliação; não aprovada para produção. Preserva navegação, textos, CTAs e restante da página. Usa fotos originais; vídeo mise-en-place somente nas opções A/AB, iniciado por ação explícita, sem áudio automático. Galeria automática com pausa, preferência de movimento reduzido e navegação manual; B tem faixa com pausa; C tem entrada única e deslocamentos limitados. Mockups gerados são referências conceituais, não assets. Sem novos serviços/loja nem publicação. QA da revisão e aprovação visual pendentes.
