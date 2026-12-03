# Auditoria global — baseline Sprint 6.1

Data: 03/12/2026. SHA cdd9f12f49a88e599a28ec26a4e34ff85b48ac16. Run 47162822130, artifact 15754903501. Checkout confirmado.

| Indicador | Baseline |
|---|---|
| Perfis aprovados | 17/17 |
| Registros de interação | 97 |
| Overflow horizontal | 0 nos 17 perfis |
| Candidatos a clipping | 0 nos 17 perfis |
| Lighthouse performance mobile | 79, 86, 90 (mediana 86) |
| Performance desktop | 99 |
| Acessibilidade / SEO / boas práticas | 100 em todas as amostras |
| LCP mobile | 2973, 3393, 2961 ms (mediana 2973 ms) |
| CLS mobile | 0,24175; 0,00065; 0,00050 |
| TBT | 0 ms nas quatro amostras |

Medidas laboratoriais, não métricas de campo ou garantia de conversão. Lighthouse atribuiu CLS elevado da amostra 1 a DM Sans e Bricolage Grotesque carregadas após renderização inicial. Elemento LCP é o retrato do hero; principal fase no relatório é atraso de renderização, não download da foto. A primeira intervenção é antecipar as duas fontes observadas, sem trocar família ou alterar a composição aprovada. Não usar nota isolada como gate; comparar as três amostras e a variabilidade. Se preloads causarem requests redundantes ou não melhorarem estabilidade, reavaliar.

## Achados
- P1: WhatsApp sem JS tinha href #contato e não abria conversa; fallback estático real e orientação no modo sem JS.
- P2: variação de CLS e LCP mobile; preloads candidatos, revalidar. Não reduzir qualidade visual sem comparação.
- P2: canonical/og:url ausentes; apontar domínio oficial, sem mudança de indexação.
- P2: validar links de imprensa/eventos e direitos da foto; QA automatizado não confirma reprodução de iframe ou disponibilidade externa.
- P3: preservar ritmo e paleta. Folha de contato 390px das 16 capturas isoladas examinada; próxima inspeção em resolução original e desktop. Não fazer redesign global.

## Gate Sprint 7
Nova execução sobre SHA exato, comparação de métricas, revisão visual, fallback e CTA sem enviar mensagem, verificação de arquivos internos não publicados. Não mesclar sem aprovação explícita.

## Sprint 7.2 — comparação e homologação técnica

Data: 03/12/2026. Candidata 0c89825e5521d84248db1b7904fdf686ae7c4997, tree a3f9cc02b7612363e7acd0f9dd580822b6d3c254. Run 47167927567 concluído com sucesso, artifact 15757166163. ZIP validado (98 entradas, CRC íntegro), checkout-sha.txt corresponde à candidata; comparação direta com artifact 15754903501 da Sprint 6.1, Lighthouse 12.8.2 em ambos.

| Métrica | 6.1 | 7.1 |
|---|---|---|
| Performance mobile (3 amostras) | 79/86/90 | 91/91/91 |
| Performance desktop | 99 | 100 |
| FCP mobile mediano | 2735,52 ms | 1542,71 ms |
| LCP mobile mediano | 2972,88 ms | 3420,31 ms |
| CLS mobile (3 amostras) | 0,24175 / 0,00065 / 0,00050 | 0 / 0 / 0 |
| TBT mobile mediano | 0 ms | 50 ms |
| Acessibilidade / SEO / boas práticas | 100 | 100 |
| Perfis de navegador | 17/17 | 17/17 |
| Registros de interação | 97/97 | 98/98 |

A primeira renderização antecipou ~44%; LCP aumentou ~15%. CLS desktop também zerou. Os relatórios mostram somente os dois WOFF2 esperados em cada execução, sem duplicação observada. Retrato LCP já é descoberto no HTML com fetchpriority=high, sem lazy; principal subparte do LCP é atraso de renderização (traço observado). Não há evidência suficiente para atribuir a variação exclusivamente aos preloads. Manter a candidata: estabilidade e consistência melhoraram, não alterar composição nem iniciar otimização especulativa. LCP mediano 3,42 s acima da referência boa de 2,5 s; acompanhar com dados reais, se disponíveis, sem confundir laboratório local com p75 de campo. TBT não é INP.

### Inspeção e verificações
- Folhas de contato das 16 seções isoladas em 390px e das 16 em 1440px examinadas. Método e contato mobile abertos também na resolução original. Sem problema de composição que justifique alteração; não equivale à inspeção individual de todos os estados/perfis.
- Relatório de geometria: 17/17 sem overflow e sem candidatos a clipping; axe zero violações automáticas, dois resultados incomplete em cada largura (não certificar conformidade WCAG integral). Fluxo 98 registros, incluindo fallback sem JS. Nenhuma mensagem enviada.
- Vercel candidata dpl_CgTu5JTR2vKBB2ZbnALENrHatj4m: HTML 200, canonical oficial e texto de afeto presentes; hero 200; /docs/AUDITORIA-SPRINT7.md e /scripts/qa/qa-flow.py retornaram 404.
- Links institucionais Senac Ourinhos, Jornada Senac e Portal Radar reabertos; receita Globo e episódio Globoplay reabertos. Três matérias CBN recuperadas por indexação com conteúdo e URLs correspondentes, acesso direto indisponível nesta ferramenta. YouTube não acessível por esta ferramenta; integração automatizada confirma criação do iframe e fallback, não reprodução externa. Instagram e envio efetivo pelo WhatsApp não testados.
- Pendências editoriais já registradas: confirmar situação das pós-graduações, aprovar voz autobiográfica com Gabriela, verificar direitos da fotografia GNT e crédito. Não se declara que foram resolvidas.
- Decisão: candidata tecnicamente homologável, ressalvas acima explícitas, aguardando autorização de merge/publicação. Nenhuma mudança de interface nesta revisão; commit documental posterior mantém arquivos públicos idênticos à candidata auditada. Produção permanece em 151efd41be51d18b4f83cfe23555f6548f65aa8d.
