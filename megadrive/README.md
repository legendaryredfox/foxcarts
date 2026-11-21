# foxcarts Mega Drive / Genesis (64 pinos)

Estado (2026-11-21): **scaffold** (estrutura criada, nada desenhado). Spec e plano em rascunho; pinagem e medidas de fontes abertas.

- `docs/spec.md`: especificação (variantes MD-2, MD-4, MD-8, MD-10, cada uma com e sem save; D30, D31).
- `docs/plan.md`: plano por fases M0 a M9 (⏸ em M1, M2, M3, M5 e M6).
- `docs/pinmap.md`: pinagem do conector de 64 pinos, cruzada em três fontes (**aguarda aprovação do usuário**).
- `docs/medidas.md`: espessura (1,6 mm), passo, contorno e dedos, com as divergências entre fontes.
- `docs/esquema.md`, `docs/bom.md`, `docs/montagem.md`, `docs/teste.md`: esqueletos a preencher nas fases M2, M4, M7.
- `hardware-v1.0/`: projeto KiCad vazio (placa de 1,6 mm, tabelas de bibliotecas apontando para `_lib/`; sem componentes). O nome do projeto continua `foxcart`, como no Famicom e no NES.
- `fab/`: vazio; gerbers, BOM e `PEDIDO.md` só depois da fase M6, e **nada vai à JLCPCB sem aprovação**.

Cada variante terá a sua pasta de hardware quando for desenhada (a primeira, MD-2 sem save, usa `hardware-v1.0/`). Gravadores: `md_rewriter` primeiro, `oscr_minimal` depois (D30).
