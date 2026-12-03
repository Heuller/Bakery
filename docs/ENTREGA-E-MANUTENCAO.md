# Sprint 8 — entrega e manutenção

Data: 03/12/2026. Responsável aprovou visualmente a Sprint 7.3 e solicitou avançar para a próxima fase. Esta etapa documenta a versão candidata sem alterar o design, conteúdo público, serviços ou infraestrutura.

## Identidade da versão

| Item | Referência |
|---|---|
| Produção anterior/atual nesta abertura | 151efd41be51d18b4f83cfe23555f6548f65aa8d |
| Deployment de produção conhecido | dpl_CLdsZFGodFx7E7BXDdyJXCoUcfo5 |
| Candidata visual aprovada | 9b63ccb66a43f4f81e0c68d4362d2647a6a37049 |
| Preview aprovado | https://umgoledegabi-9b7s0d3rt-heullers-projects.vercel.app/#contato |
| Auditoria candidata | https://github.com/Heuller/Bakery/actions/runs/47171749420 |
| Branch de entrega | atelie/sprint-8-entrega |
| Domínio oficial | https://umgoledegabi.vercel.app/ |

Produção estava quatro commits atrás da candidata, sem divergência. A revisão documental não deve alterar nenhum arquivo do conjunto publicado. Confirmar árvore de assets e blobs de index.html, styles.css, main.js, vercel.json e testes antes da entrega.

## Estado dos gates

- [x] Sprint 7.2: auditoria comparativa, 17/17 perfis, 98/98 registros de interação, mediana mobile 91, desktop 100; baseline anterior à mudança de contato.
- [x] Sprint 7.3: aprovação visual explícita do responsável; preview Vercel READY, HTML 200 e presença dos links de Instagram e WhatsApp confirmada.
- [ ] Conferir resultado completo da auditoria 47171749420 e evidências do contato/rodapé.
- [ ] Conferir auditoria do SHA de entrega e equivalência dos arquivos públicos.
- [ ] Autorização expressa de merge/publicação definitiva; aprovação visual não substitui este gate.
- [ ] Verificar situação de direitos e revisão editorial conforme seção de pendências.
- [ ] Após release, validar domínio oficial e atualizar registro do SHA de produção.

## Invariantes

- Mobile-first; manter hero e foto das rosquinhas, retrato com croissants, mosaico do repertório, blocos de educação, imprensa, método e gato do contato.
- WhatsApp amarelo como contato primário; Instagram creme como alternativa para mensagem direta; CTA rosa de perfil no rodapé. Preservar as quatro modalidades, a mensagem pré-preenchida e o fallback sem JS.
- Um único controle de movimento no rodapé; respeitar preferência por movimento reduzido.
- Atribuição distinta das duas galerias. Não usar imagens sintéticas como documentação histórica.
- Não adicionar analytics, pixels, back-end ou despesas sem autorização.
- Publicar apenas index.html, styles.css, main.js e assets/, pela configuração de saída dist; manter docs/, GabiSite/ e scripts/ fora do deployment.

## Roteiro de publicação

1. Consultar main e branch de entrega; confirmar SHA e ausência de divergência. Conferir resultado da auditoria e identidade da preview.
2. Após autorização expressa, fazer fast-forward de main com proteção por SHA esperado ou merge normal se houver divergência revisada; nunca forçar atualização.
3. Confirmar main, deployment Vercel target production, estado READY e alias oficial.
4. Conferir HTTPS e HTML 200 no domínio oficial; canonical, Open Graph, texto de afeto, CTA Instagram, WhatsApp e player; CSS/JS e imagens principais 200. Conferir docs e scripts 404. Não enviar mensagens nem testar com dados reais.
5. Validar no aparelho real: menu mobile, opções do WhatsApp, abertura de conversa no Instagram, perfil, player YouTube (depende de permissão externa) e controle de movimento. Usar somente abertura e fechar sem enviar.
6. Registrar SHA final, deployment, data, evidências, exceções e decisão. Não declarar homologação de recursos externos com base apenas em HTML.
7. Se regressão importante: manter/reverter para release de produção anterior identificado acima, com autorização. Não reescrever histórico ou mudar domínios.

## Manutenção

- **Conteúdo:** editar somente os blocos necessários; verificar fatos, nomenclatura e voz. Novas participações entram em eventos/imprensa quando relevantes comercialmente e documentadas.
- **Contato:** atualizar número no JS e fallback HTML juntos. Conferir Instagram perfil e DM. Não prometer prazo de resposta ou disponibilidade.
- **Fotografia:** conservar originais; obter autorização de uso comercial, créditos e dimensões. Não deduzir autoria pelo conteúdo. Otimizar WebP mantendo qualidade.
- **QA:** toda alteração de interface exige teste de geometria, teclado, estados, responsividade e fluxo. Reutilizar workflow existente; artefatos retidos 14 dias, preservar relatórios relevantes antes de expirar.
- **Desempenho:** Lighthouse é laboratório. Mediana e variabilidade antes/depois, sem perseguir nota 100. LCP da 7.1 acima de 2,5 s em laboratório (3,42 s); não equivale a p75 de campo. Não introduzir rastreamento para medir sem autorização.
- **Segurança editorial:** não publicar documentos internos. O repo e Drive têm permissões próprias; o isolamento de deploy não revoga acessos históricos.

## Pendências reais para o responsável e Gabriela

| Pendência | Tratamento |
|---|---|
| Revisão dos textos autobiográficos e escopo dos serviços | Aprovação da profissional; primeira pessoa é redação editorial, não transcrição literal |
| Especialização em Docência no Ensino Superior e MBA em Gestão Escolar | Confirmar situação e denominação; site não afirma titulação concluída |
| Fotografia Que Seja Doce | Confirmar autorização de republicação e crédito com titular dos direitos; já presente no release anterior, não presumir permissão pela disponibilidade pública |
| Acervo próprio e produções dos alunos | Confirmar autorização e autoria quando aplicável |
| WhatsApp e Instagram | Teste real de abertura sem enviar mensagens; integração depende de aplicativos externos |
| YouTube | Teste de reprodução incorporada; link alternativo permanece |
| CBN | Verificação direta em navegador real; indexação recuperada não comprova acesso atual |
| Safari/iOS, Firefox e navegador interno do Instagram | Teste manual complementar; Chromium automatizado não equivale a cobertura universal |
| Modalidade e disponibilidade das aulas | Só divulgar quando confirmadas |

Não bloquear por perfeccionismo nem declarar resolvidas pendências que dependem de terceiros. Resolver direitos e informação profissional antes de considerar entrega editorial definitivamente encerrada.
