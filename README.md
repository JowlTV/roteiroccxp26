# Roteiro CCXP26 — mapa interativo

Mapa interativo da **CCXP26** (São Paulo Expo, 03 a 06/12/2026) para montar o seu próprio roteiro.

**Acesse:** https://jowltv.github.io/roteiroccxp26/

## O que tem
- **Mapa** com todos os pontos da legenda oficial: estandes numerados, palcos, áreas CCXP e serviços (banheiros, hidratação, posto médico, guarda-volumes…). Passe o mouse para ver o que é cada ponto.
- **Programação** completa de todos os dias e palcos: toque numa atividade para colocá-la no roteiro; ⓘ mostra descrição, apresentadores e convidados.
- **Experiências CCXP e ativações** dos estandes, com como participar e restrições.
- **Meu roteiro**: junte painéis, ativações e planos próprios; aviso de horários em conflito; exporte em **JPG**, **PDF** (imprimir → salvar como PDF) ou **link** para abrir em outro celular.

O roteiro fica salvo só no seu navegador — nada é enviado para servidor.

## Rodar / atualizar
`index.html` é um arquivo único, é só abrir no navegador.

Os dados ficam em `fonte/`:
| arquivo | conteúdo |
|---|---|
| `det.json` | programação (painéis, horários, descrições) |
| `ativ.json` | experiências/ativações dos estandes |
| `pts.json`, `srv.json` | posições dos pontos no mapa |
| `tpl.html` | layout e código da página |

Depois de editar, gere de novo:
```
python3 fonte/build.py - https://jowltv.github.io/roteiroccxp26/ index.html roteiroccxp26
```
O primeiro argumento é um JSON de roteiro inicial (`-` = vazio).

Dados coletados de ccxp.com.br em 29/11/2026. A programação está sujeita a alterações — confira sempre o site e o app oficiais. Projeto de fã, sem vínculo com a CCXP.

## Estatísticas
O site no github.io conta acessos e ações (ex.: atividade adicionada ao roteiro, exportar JPG, gerar link) com o [GoatCounter](https://www.goatcounter.com/), sem cookies. Nenhum dado do roteiro é enviado — só o nome da ação. O código do contador é o 4º argumento do `build.py` (vazio = sem estatísticas).

## Usar sem internet
O site é um app instalável (PWA): abra o link uma vez com internet e use **Instalar app** (Android/Chrome) ou **Compartilhar → Adicionar à Tela de Início** (iPhone/Safari). Passo a passo em [`instalar.html`](instalar.html). Arquivos: `manifest.json`, `sw.js` e os ícones. Ao publicar uma versão nova, troque o nome do cache (`V`) em `sw.js` para forçar a atualização.
