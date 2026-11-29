# Plano — foxcarts Mega Drive (rascunho)

Base: `megadrive/docs/spec.md`, `CLAUDE.md` seção 9 (fases e ⏸) e o método do Famicom e do NES (`docs/plan.md`, D27). Rascunho de 2026-11-21. Nada iniciado. Marque o que for feito.

**Ordem de variantes:** MD-2 sem save → MD-2 com save → MD-4 → MD-8 → MD-10 (cada uma depois de a decisão de exceção, Q-MD1 e Q-MD2, ser tomada). Uma placa de cada vez; ao fim de cada fase, commit.

**Gravadores (D30):** `md_rewriter` primeiro, `oscr_minimal` depois.

## Fase M0 — Preparação

- [x] Pasta `megadrive/` (`docs/`, `hardware-v1.0/` com projeto KiCad vazio de 1,6 mm, `fab/`), `README.md` (scaffold, 2026-11-21).
- [x] Q-MD1 a Q-MD5 respondidas (2026-11-21, D31); medidas e pinmap em rascunho (`medidas.md`, `pinmap.md`).
- [ ] Clonar em `vendor/` só leitura: `soniccd123/OpenDrive-Genesis`, `soniccd123/Genesis-FeRAM-Cart`, Open-ED (Krikzz). **Conferir a licença antes de usar qualquer coisa**; só estudo.

## Fase M1 — Referência ⏸

- [x] (rascunho, aguarda ⏸) Pinagem do conector de 64 pinos de **três fontes**, cruzadas: `oscr_minimal/boards/16_bits/docs/pinmap.md`, `md_rewriter/Hardware` (netlist EasyEDA) e fonte pública (ex. Plutiedev, SegaRetro, esquema de cartucho aberto). Gerar `megadrive/docs/pinmap.md` e listar divergências em `docs/decisoes.md`.
- [ ] Confirmar o significado de `/CE0`, `/CAS0`, `/CAS2`, `/TIME`, `/ASEL`, `/LWR`, `/UWR`, `/OE`, `/AS`, `/CART`, `/VRES`, `/DTACK`.
- [ ] Mapa de memória: ROM `$000000`–`$3FFFFF`, janela de SRAM e registrador `$A130F1`, SSF2 (`$A130F3`–`$A130FF`), região do Paprium.
- [ ] Tempo de acesso de ROM do 68000 do MD e margem de uma SST39SF040-70 (e do 74HC/74HCT).
- [ ] Como o `md_rewriter` e o `oscr_minimal` endereçam e gravam: palavras, `/UWR` e `/LWR`, ID, comandos `5555h`/`2AAAh` em pares de 8 bits. Escrever `docs/referencia/megadrive-gravacao.md`.
- [x] (fontes abertas) Espessura 1,6 mm, passo 2,54 mm, contorno 83 × 64 mm (medida do usuário, D38), dedos 2,0 × 6,5 ou 1,52 × 6,0 mm; falta a altura da carcaça e o dedo exato (`medidas.md`). Conferir com cartucho real é opcional.
- **Saída:** pinmap aprovado, contrato com os gravadores fechado.

## Fase M2 — Esquemático conceitual ⏸ (MD-2)

- [x] (rascunho 2026-11-22, aguarda ⏸) Blocos: conector, 4× SST39SF040 em **soquete PLCC-32 THT** (2 pares; D33), decodificação do par (74HC139 ou lógica mínima), `/CART` ao GND, desacoplamento.
- [ ] Variante com save: SRAM 62256 SOP-28 + CR2032 (D31, exceção à regra de bateria), `$A130F1`, `/CAS2`; o footprint SOIC-28 também aceita FRAM FM1808B-SG; circuito da bateria (diodos, `/CE` em baixa) a definir em M2.
- [x] (rascunho 2026-11-22) BOM THT em `megadrive/docs/bom.md` e `megadrive/COMPONENTS.md`; preço, estoque e duas fontes por linha PENDENTES.
- **Saída:** blocos e BOM aprovados.

## Fase M3 — Footprints ⏸

- [x] (provisório, D35) `_lib/foxcarts.pretty/MD_Edge_64.kicad_mod` (2×32 pads; medidas do cartucho real e de fonte pública, **atribuição se vier de repositório**) e símbolo no `_lib/foxcarts.kicad_sym`.
- [ ] Reaproveitar `PLCC-32_THT-Socket` (já em `_lib/`, D33) e DIP-28.
- [ ] Contorno do corpo (a medir) e aba; pesquisar o perfil do cartucho MD (largura, recortes).

## Fase M4 — Esquemático

- [x] (2026-11-22, D37) Gerar com `tools/gen_md.py` (modelo `tools/gen_nes.py`): ERC 0.
- [x] (2026-11-22, D37) `tools/check_netlist.py --board md`: 64 pinos, VCC/GND de todo CI, `/CE`/`/OE`/`/WE` das flash só das fontes previstas.

## Fase M5 — Layout e roteamento ⏸

- [ ] `tools/layout_md.py`, `route_md.py` (reaproveita `route_nes.py` e `route_astar.py`; lições do D27: pontos de teste nos fingers, `-mp 8`, MCP `import_ses`).
- [ ] DRC 0; zonas de GND nas duas faces; altura dos soquetes versus carcaça.
- [ ] Renders; revisão visual do usuário.

## Fase M6 — Fabricação ⏸

- [ ] Gerbers, BOM, zip e `PEDIDO.md` (espessura confirmada, acabamento, chanfro). **Nada vai à JLCPCB sem aprovação.**
- [ ] Visualizador independente.

## Fase M7 — Montagem e teste

- [ ] `megadrive/docs/{bom,montagem,teste}.md`.
- [ ] Continuidade, curto 5 V–GND, continuidade dos fingers aos CIs.

## Fase M8 — Primeira gravação

- [ ] **Via `md_rewriter`**: entrada de chip para o par SST39SF040, comandos `5555h`/`2AAAh` em 8 bits em paralelo, `boardLimit` do MD-2, ID `BFB7` repetido, `mdrewriter-cli`, ROM de teste, leitura de volta e CRC32. Mudança no código do `md_rewriter` é **tarefa do usuário** (repositório fora deste, somente leitura aqui); eu escrevo a nota de requisitos.
- [ ] **Via `oscr_minimal`**: o mesmo no `MdFlash.cpp`, depois de o usuário encomendar `boards/16_bits`.
- [ ] Rodar no Mega Drive real; logs em `docs/historico/`.

## Fase M9 — MD-2 com save e variantes maiores (cada uma, depois de decidida)

- [ ] MD-2 com save: SRAM, `$A130F1`, teste de persistência.
- [ ] MD-4: flash de 16 bits (se Q-MD1 aprovar SMD) ou 8 soquetes.
- [ ] MD-8: mapper SSF2 (registradores, janelas de 512 KB), flash de 8 MB.
- [ ] MD-10: mapa do Paprium, `/DTACK`; só depois de Q-MD2 e pesquisa.

## Dependências e caminho crítico

M0 (respostas) → M1 (pinmap, medidas) → M2 → M3 → M4 → M5 → M6 → encomenda (aprovação) → M7 → M8. O caminho crítico do MD-2 é **M1**: sem medidas do cartucho e sem pinagem confirmada em três fontes não há footprint. O gravador `md_rewriter` já existe; a mudança de firmware é paralela a M2–M6.

## Pendências do usuário (para destravar M1)

- Aprovar `megadrive/docs/pinmap.md` (⏸).
- Opcional: medir um cartucho Mega Drive (dedos, altura da carcaça) para fechar as divergências de `medidas.md`.
- Confirmar que a unidade do `md_rewriter` está disponível para o teste e quem altera o firmware dele.
