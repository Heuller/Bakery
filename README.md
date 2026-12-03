# Um Gole de Gabi · Bakery

Site profissional de Gabriela Salomão David — confeitaria, panificação, docência e educação gastronômica.

- Domínio oficial: https://umgoledegabi.vercel.app/
- Instagram: https://www.instagram.com/umgoledegabi/
- Repositório: https://github.com/Heuller/Bakery

Landing page estática, mobile-first, em português. HTML, CSS e JavaScript nativos, sem framework, banco de dados, formulário servidor, rastreamento instalado ou dependências de execução próprias. Fontes via Google Fonts; player oficial do YouTube sob demanda. A Vercel publica somente a pasta dist construída a partir da lista explícita de arquivos em vercel.json.

## Estado da entrega — 03/12/2026

Produção confirmada no commit 151efd41be51d18b4f83cfe23555f6548f65aa8d (Sprints 3–5). Candidata visual aprovada: 9b63ccb66a43f4f81e0c68d4362d2647a6a37049 (Sprint 7.3). Esta revisão de entrega é somente documental e preserva os arquivos públicos da candidata. Auditoria da 7.3: https://github.com/Heuller/Bakery/actions/runs/47171749420. Verificar resultado antes de publicar; não confundir aprovação visual, preview disponível e release autorizado.

Leia [entrega e manutenção](docs/ENTREGA-E-MANUTENCAO.md), [auditoria global](docs/AUDITORIA-SPRINT7.md) e [registro de decisões](docs/ATELIE-BAKERY.md) antes de alterar o projeto. O histórico anterior do README está no Git; este documento substitui suas instruções obsoletas.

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
