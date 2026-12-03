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
