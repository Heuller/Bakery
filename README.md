# Um Gole de Gabi · Bakery

Site profissional de Gabriela Salomão David — confeitaria, panificação, docência e educação gastronômica.

- Domínio oficial: https://umgoledegabi.vercel.app/
- Instagram: https://www.instagram.com/umgoledegabi/
- Repositório: https://github.com/Heuller/Bakery

Landing page estática, mobile-first, em português. HTML, CSS e JavaScript nativos, sem framework, banco de dados, formulário servidor, rastreamento instalado ou dependências de execução próprias. Fontes via Google Fonts; player oficial do YouTube sob demanda. A Vercel publica somente a pasta dist construída a partir da lista explícita de arquivos em vercel.json.

## AC9.3 • Candidata em revisão

[Prévia protegida](https://umgoledegabi-287a8jhwm-heullers-projects.vercel.app/) · Revisão funcional `83e6860806b3`. A integração e a publicação dependem de aprovação.

A apresentação diferencia aulas particulares de consultoria e treinamento em Ribeirão Preto e região. A consultoria inclui um atalho para treinamento. A mensagem editável de WhatsApp não presume que o estabelecimento seja um restaurante. Destino do contato preservado.

Conferir as quatro escolhas na área de contato e comparar o rascunho com a mensagem do link sem enviá-la. O pacote inclui sitemap.xml e robots.txt, dados estruturados, descrição da imagem social e rótulos acessíveis revisados.

## Estado da entrega — 03/12/2026

**Projeto concluído, aprovado pelo responsável e publicado em produção.** A versão final incorpora as Sprints 1–8, inclusive método de ensino, contato pelo Instagram e acabamento do rodapé. Não há novas intervenções criativas previstas. Alterações futuras são manutenção ou evolução sob solicitação.

| Registro | Evidência |
|---|---|
| Versão final auditada | [`d844ad836ee193f59a4c3f4115630e23000b2cf2`](https://github.com/Heuller/Bakery/commit/d844ad836ee193f59a4c3f4115630e23000b2cf2) |
| Deployment final | [Vercel — dpl_HqgdMkWBYtGc1sfYdSZTwfyLXiH1](https://vercel.com/heullers-projects/umgoledegabi) |
| Sprint 7.3 | [Auditoria 47171749420 — sucesso](https://github.com/Heuller/Bakery/actions/runs/47171749420) |
| Sprint 8 | [Auditoria 47172527176 — sucesso](https://github.com/Heuller/Bakery/actions/runs/47172527176) |
| Release anterior (referência de rollback) | `151efd41be51d18b4f83cfe23555f6548f65aa8d` — dpl_CLdsZFGodFx7E7BXDdyJXCoUcfo5 |

Publicação autorizada expressamente pelo responsável, merge fast-forward de main sem divergência e deployment READY no domínio oficial. Na conferência pós-publicação: HTML, CSS, JavaScript e retrato principal retornaram HTTP 200; texto sobre respeito e afeto, canonical oficial, WhatsApp, link de mensagem direta do Instagram e CTA do rodapé presentes. Documentação de entrega e script de QA retornaram HTTP 404. Ambas as auditorias finalizaram com sucesso, incluindo Chromium, axe, jornada sem envio e Lighthouse. O commit de encerramento do README é exclusivamente documental, sem alteração dos arquivos servidos pelo site.

### Histórico consolidado

| Sprint | Entrega |
|---|---|
| 1 | Diagnóstico, planejamento e preservação do que funcionava |
| 2 | Identidade Pop Editorial, hero fotográfico, galeria de produções próprias e vídeo |
| 3 | Serviços: consultoria, treinamento de equipes e aulas particulares |
| 4 | Repertório técnico responsivo, filtros, fotografias e diálogo acessível |
| 5 | Trajetória, formação pedagógica, eventos, Que Seja Doce, imprensa e vídeo |
| 6 | Método de trabalho, autonomia, paciência, respeito e afeto; contato geral |
| 7 | Auditoria comparativa, carregamento de fontes, canonical, fallback sem JS, contato Instagram e rodapé |
| 8 | Homologação, documentação, merge e publicação definitiva |

Na Sprint 7.1, Lighthouse registrou mediana de desempenho mobile 91/100 e desktop 100/100, contra 86 e 99 na Sprint 6.1; acessibilidade, SEO e boas práticas 100 nas amostras. FCP mobile mediano de 1,54 s e CLS zero; LCP mediano de 3,42 s, acima da referência de 2,5 s. Esses números são laboratoriais da versão anterior ao acabamento 7.3; não são métricas de visitantes reais nem certificação integral de acessibilidade. Os relatórios finais estão nas execuções acima.

### Decisões e pendências de manutenção

- Posicionamento central: educadora gastronômica, com técnica, experiência, autonomia, paciência e afeto.
- WhatsApp amarelo como contato primário, Instagram creme como alternativa de mensagem direta e botão rosa para o perfil no rodapé. Quatro modalidades de contato; não alterar sem motivo e aprovação.
- Manter as galerias com atribuição distinta, as imagens reais, a formação pedagógica em destaque e o controle único de movimento no rodapé.
- Confirmar com Gabriela a redação autobiográfica, a situação acadêmica das pós-graduações, a autoria e os direitos de uso de fotografias (especialmente GNT), vídeos e produções dos alunos.
- Testar abertura dos aplicativos de contato, reprodução incorporada do YouTube, matérias da CBN em navegador real, Safari/iOS, Firefox e navegador interno do Instagram. Não enviar mensagens durante QA; não tratar links presentes como entrega efetiva de mensagens.
- Não instalar rastreamento nem prometer resultados, preços, credenciais ou disponibilidade sem confirmação. Documentação fora do deployment não altera permissões do GitHub ou Drive.

Leia [entrega e manutenção](docs/ENTREGA-E-MANUTENCAO.md), [auditoria global](docs/AUDITORIA-SPRINT7.md) e [registro de decisões](docs/ATELIE-BAKERY.md) antes de alterar o projeto. Esses documentos preservam registros históricos e gates da época; para o estado final de publicação, prevalece este README. As ressalvas externas não foram declaradas resolvidas pelo encerramento técnico.

## Arquitetura

| Arquivo | Função |
|---|---|
| index.html | Conteúdo, âncoras, metadados, SVGs, links e estrutura semântica |
| styles.css | Estilos, tokens, layouts responsivos e estados de interação |
| main.js | Mensagens WhatsApp, galerias, filtros, diálogo, controle de movimento, player YouTube sob demanda |
| assets/img/ | Imagens otimizadas e fotografia documental |
| assets/video/ | Vídeos e pôsteres locais; mise en place em uso |
| GabiSite/ | Originais de trabalho, não publicados |
| docs/ | Pesquisa, evidências, decisões e manutenção; não publicados |
| scripts/qa/ | Testes de navegador, fluxo e Lighthouse; não publicados |
| vercel.json | Build e lista de arquivos públicos |
| .github/workflows/auditoria-bakery.yml | Auditoria das branches atelie/** e acionamento manual |

## Rodar localmente

Na raiz do repositório, com Python 3:

```sh
python -m http.server 4173 --bind 127.0.0.1
```

Abrir http://127.0.0.1:4173/. Este servidor é somente para desenvolvimento local; serve toda a raiz, inclusive documentos. Para reproduzir o empacotamento público em ambiente POSIX:

```sh
mkdir -p dist
cp index.html styles.css main.js dist/
cp -R assets dist/
python -m http.server 4173 --bind 127.0.0.1 --directory dist
```

Não servir a raiz do repositório como site público.

## Direção e conteúdo

Pop Editorial: creme #FFF7EA, cacau #1E1411, vermelho #C8281C, rosa #FF9EC0 e amarelo #FFD23F. Bricolage Grotesque para títulos, DM Sans para texto. Molduras, sombras deslocadas e etiquetas fazem parte da identidade. Preservar mobile-first, fotografia real, legibilidade e a linguagem em primeira pessoa.

A oferta central é consultoria de cozinha para restaurantes e cafeterias, treinamento de equipes e aulas particulares. Educação gastronômica é o fio condutor: compreender técnicas, desenvolver autonomia e ensinar com respeito e afeto. Não prometer resultados financeiros, inventar depoimentos, títulos, preços ou resultados.

A galeria Da minha bancada apresenta produções próprias; o repertório técnico inclui produções de Gabriela e alunos sem autoria individual determinada. Que Seja Doce: vencedora do desafio peruano de 2022, não de uma temporada inteira. Formação pedagógica ainda requer confirmação da situação acadêmica.

## Alterações frequentes

| Alteração | Onde |
|---|---|
| Textos, serviços, títulos, links e legendas | index.html |
| Paleta, espaçamento, responsividade | styles.css |
| WhatsApp | main.js (WHATSAPP_NUMBER e MESSAGES) e fallback estático de #wa-go em index.html |
| Instagram | links de perfil e mensagem direta em index.html |
| Repertório | .rep-grid, títulos, categorias, alt e dimensões em index.html |
| Galeria animada | HTML inicial e lista items em main.js |
| Metadados | title, description, canonical e Open Graph no head |
| Player | .press-video e inicialização correspondente em main.js |
| Movimento | controle único no rodapé; preservar preferência do sistema e persistência |

Não alterar só o número no JS: manter também o fallback sem JavaScript sincronizado. Imagens novas devem ter autorização, dimensões reais, alt apropriado e formato leve. Não adicionar conteúdo interno ao diretório publicado. Verificar links externos sem enviar mensagens.

## Processo de publicação

Trabalhar em branch atelie/**, gerar preview Vercel, conferir a auditoria do SHA exato e obter autorização expressa antes de avançar main. Não usar force-push. Confirmar deployment de produção e domínio oficial após publicação, inclusive 404 nos documentos internos. Para rollback, promover deployment de produção anterior autorizado ou reverter os commits em nova revisão, sem reescrever o histórico. Ver checklist em docs/ENTREGA-E-MANUTENCAO.md.
