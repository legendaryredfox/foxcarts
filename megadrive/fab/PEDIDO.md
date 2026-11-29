# Pedido JLCPCB, foxcarts Mega Drive MD-2 v1.0 (gerbers gerados em 2026-11-23, NADA ENVIADO)

| Item | Valor |
|---|---|
| Camadas | 2 |
| Espessura | **1,6 mm** (`docs/medidas.md`, D31; o usuário mediu 2 mm e escolheu manter 1,6) |
| Dimensões | **83,0 × 64,0 mm** (medida do usuário, D38), dedos incluídos |
| Furos de fixação | 2 × Ø 6,75 mm, não galvanizados (NPTH), centros em 6,5 mm da borda lateral e 33 mm acima da borda dos dedos (D39). Diâmetro PENDENTE: o usuário mediu 6 mm |
| Dedos | 64 contatos de 1,905 × 6,858 mm, sem máscara (dado online, D43; o usuário mediu 12,5 mm, mas pediu os dados online) |
| Acabamento, cor, chanfro | a decidir (ver `famicom/fab/PEDIDO.md`, avisos 1 e 2): HASL sem chumbo é a decisão atual; chanfro de 20° a 30° na borda dos dedos; ENIG é opcional e pago |
| Quantidade | 5 |
| Arquivos | `gerbers-v1.0/` (gerbers, `foxcart-PTH.drl`, `foxcart-NPTH.drl`, mapas, `.gbrjob`) e `foxcart-v1.0-gerbers.zip` (9 arquivos: o que se envia). Gerados com `kicad-cli` 10.0.8 de `hardware-v1.0/foxcart.kicad_pcb` |
| Estado | layout roteado, DRC 0, 0 ligações abertas, `check_netlist --board md` OK (D40). Contorno conferido em texto: 83,0 × 64,0 mm. Furos NPTH em (106,5; 81,0) e (176,5; 81,0), Ø 6,75 mm |

**Nada vai à JLCPCB sem a aprovação do usuário** (CLAUDE.md seção 0, fase 6).

## Antes de enviar (todos PENDENTES)

1. **Dedo (D35, D43):** 1,905 × 6,858 mm vem de 19 repositórios abertos, não de medida nossa; o usuário mediu 12,5 mm no cartucho. Se o cartucho real mostrar contato além de 6,858 mm, refazer (`gen_md_edge.py` + `layout_md.py`).
2. **Furo Ø 6,75 mm** (smdCart) contra 6,0 mm medido pelo usuário (D39). Furo maior que o poste não prende; menor não entra.
3. **Soquete PLCC** (diâmetro do pino 0,8 mm do footprint, altura na carcaça) e as 3 medidas da carcaça (cantos, entalhe) (D36).
4. **Visualizador independente:** não havia `gerbv` na máquina. Abrir o zip no visualizador da JLCPCB ou no KiCad Gerber Viewer e conferir contorno, abertura de máscara dos 64 dedos, furos NPTH e que não há cobre sob os dedos além dos pads.
5. Chanfro de 20° a 30° na borda dos dedos e acabamento (HASL ou ENIG) a escolher na página de pedido.
6. **Aprovação do usuário na fase 6.**
