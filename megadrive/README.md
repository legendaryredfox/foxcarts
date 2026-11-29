# foxcarts Mega Drive / Genesis (64 pinos)

Estado (2026-11-22): **esquemático do MD-2 sem save feito** (ERC 0, `check_netlist --board md` OK, D37); footprint do conector **provisório** (D35); layout ainda não. Spec e plano em rascunho; pinagem e medidas de fontes abertas.

- `docs/spec.md`: especificação (variantes MD-2, MD-4, MD-8, MD-10, cada uma com e sem save; D30, D31).
- `docs/plan.md`: plano por fases M0 a M9 (⏸ em M1, M2, M3, M5 e M6).
- `docs/pinmap.md`: pinagem do conector de 64 pinos, cruzada em três fontes (**aguarda aprovação do usuário**).
- `docs/medidas.md`: espessura (1,6 mm), passo, contorno e dedos, com as divergências entre fontes.
- `docs/esquema.md`, `docs/bom.md`, `docs/montagem.md`, `docs/teste.md`: esqueletos a preencher nas fases M2, M4, M7.
- `hardware-v1.0/`: `foxcart.kicad_sch` gerado por `tools/gen_md.py` (J1, U1–U5, C1–C5, JP1); PCB ainda vazia (placa de 1,6 mm, tabelas de bibliotecas apontando para `_lib/`). O nome do projeto continua `foxcart`, como no Famicom e no NES.
- `fab/`: vazio; gerbers, BOM e `PEDIDO.md` só depois da fase M6, e **nada vai à JLCPCB sem aprovação**.

Cada variante terá a sua pasta de hardware quando for desenhada (a primeira, MD-2 sem save, usa `hardware-v1.0/`). Gravadores: `md_rewriter` primeiro, `oscr_minimal` depois (D30).
