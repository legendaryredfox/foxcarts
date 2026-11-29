# Continuação: estado atual e como retomar

Atualizado: 2026-11-18.

## Estado

- **Fase 0 concluída** (sem commit ainda): `git init` feito, pesquisa em `docs/historico/`, `docs/decisoes.md`, `.gitignore`, clones em `vendor/` (ignorado pelo git).
- **Fase 1 em andamento**: `famicom/docs/pinmap.md` (rascunho, 3 fontes) e `docs/referencia/mapper30.md` (rascunho) feitos. `docs/referencia/flash-sst39sf040.md` feito (datasheet preliminar de terceiro; reconferir no oficial). Falta: pinos do DIP-32 (PENDENTE), circuito autogravável (sem esquemático real; derivar na fase 2), aprovação do usuário. Risco anotado: `NESmaker_ID()` lê o ID com A14=1.

- **Fase 2 em andamento**: `famicom/docs/esquema-conceitual.md` (rascunho). Commit d81314d cobre as fases 0–1. Área da PCB conferida (cabe, apertado); falta o usuário aprovar o bloco e medir carcaça/cartucho.

- **Fase 3 em andamento**: `_lib/foxcarts.pretty` (fingers + DIPs + jumpers) e `famicom/docs/contorno.md` prontos. Falta: SRAM sem soquete, furos da carcaça (medir), aprovação do usuário.

- **Fase 4 concluída em rascunho**: `famicom/hardware-v1.0/foxcart.kicad_sch` (J1, U1–U6, C1–C6, JP1, JP2), ERC 0 erros/0 avisos, `tools/check_netlist.py` OK (testado com netlist adulterada: detecta). Falta: render visual do esquema (rótulos sobrepostos?), revisão do usuário, fase 5.

- **Fase 5 em andamento (2026-11-20)**: zonas GND preenchidas, ligações abertas 20 → 1. DRC restante (D15/D16 em `decisoes.md`): 1 ligação entre dois fragmentos da zona GND em F.Cu (ilha não identificada), 1 violação de borda (`CHR_B0` perto do rasgo interno), 3 `starved_thermal` (U3 pino 10, U5 pino 7), 8 avisos de silk (refs dos U sobre a serigrafia vizinha). Rodar o DRC com `kicad-cli pcb drc --refill-zones --save-board` (o MCP/SWIG não preenche zona com segurança) e reaplicar `solder_mask_bridge: ignore` no `.kicad_pro` depois de qualquer `save_board` do MCP.

- **Fase 5, atualização 2026-11-20 (fim da sessão)**: roteamento concluído. DRC = 0 violações e 0 ligações abertas, ERC 0, `check_netlist.py` OK. D18 resolvido (nada sob os fingers). Renders 3D em `docs/img/`. Falta: revisão visual do usuário (⏸ fase 5), medir cartucho real (espessura, pinos 31/45/46), depois fase 6. Repositório publicado em `github.com/legendaryredfox/foxcarts`. Lembrete: o `save_board` do MCP reescreve o `.kicad_pro` (volta `solder_mask_bridge` para `error`); reaplicar `ignore`.

- **Fase 6 (preparação, 2026-11-21)**: recortes do contorno mantidos (D19; houve uma remoção e uma restauração, a placa voltou ao estado do commit `1efe989`). DRC 0/0, ERC 0, `check_netlist.py` OK. Gerbers, drill, zip (`famicom/fab/`), `bom-v1.0.csv`; `PEDIDO.md` (D20: verde, HASL, sem chanfro pago), `famicom/docs/bom.md`, `montagem.md`, `teste.md` (rascunhos). Descrição do repositório e título do README não limitam o projeto a NES/Famicom. **Nada enviado à JLCPCB.** Falta: revisão visual do usuário (⏸ fase 5), abrir o zip num visualizador independente, preços/fornecedores da BOM, medir espessura da PCB e pinos 31/45/46 num cartucho real, aprovar a fase 6.

- **Gravador (2026-11-21)**: o usuário decidiu usar o `oscr_minimal` (D22). G0 (gravador Uno) segue no escopo com prioridade baixa; guia de protoboard em rascunho em `tools/gravador_uno/`, shield KiCad não feito. TommyPROM clonado em `vendor/` (uso autorizado, D21). Fase 8 depende de o usuário encomendar `oscr_minimal/boards/famicom` (v1.1, revisar layout antes). Roteiro de bancada: `oscr_minimal/docs/referencia/teste-de-bancada.md`.

- **Fase 9, NES (2026-11-21)**: aberta pelo usuário. `nes/docs/pinmap.md` (72 pinos; n, o e c concordam; rascunho aguardando aprovação). CIC decidido (D-N1): soquete DIP-16 para CIC original **e** footprint de clone em MCU, só um montado por vez. Console de teste: "Turbo Game CCE" com slots de 60 e 72 pinos (D-N4). Clones novos em `vendor/`: `nes-cnrom`, `Cartridge-NES`. Próximo: footprint 72 pinos (passo 2,50 mm, D-N2), esquema NES reaproveitando a lógica do Famicom, medidas (D-N3).

- **NES, esquemático e footprint (2026-11-21)**: `nes/hardware-v1.0/foxcart.kicad_sch` (gerado por `tools/gen_nes.py`), footprint `NES_Edge_72`, símbolos do CIC e do ATtiny; ERC 0; `check_netlist.py --board nes` OK. Contorno proposto em `nes/docs/contorno.md` (D25: 100 × 64,1 mm, dentro do pedido barato). Falta: aprovação do `nes/docs/pinmap.md` e `cic.md`, PCB (layout), BOM/montagem/teste. Ver `nes/README.md`.

- **Roteiro (2026-11-21)**: Famicom → NES → Mega Drive → SNES (Super FX com processador alternativo). Ver `docs/roadmap.md` e D26.

- **NES, layout (2026-11-21)**: placa roteada (100 × 78,1 mm), DRC 0, paridade 0, `check_netlist --board nes` OK; renders em `docs/img/foxcarts-nes-v1.0-*.png`; gerbers/zip/BOM/`PEDIDO.md` em `nes/fab/` (não enviados). `sh tools/build_nes.sh` refaz a placa a partir do roteamento da placa temporária. Falta: aprovação do pinmap e do `cic.md`, medir cartucho NES real (D-N3), revisão do usuário, gerbers em visualizador independente.

- **Famicom v1.1 e NES v1.1 (2026-11-21/22)**: flash em PLCC-32 com soquete THT (D33), DRC 0, gerbers/BOM/renders v1.1 e `COMPONENTS.md` (lista de compras) feitos. Nada enviado à JLCPCB. Substitui as notas acima sobre DIP-32.

- **Mega Drive (2026-11-22)**: só scaffold. Fase M1 (referência) em rascunho: `megadrive/docs/pinmap.md` (3 fontes, sem divergência de pino) **aguarda aprovação do usuário (⏸)**. Ainda PENDENTES em fonte primária: significado de `/ASEL` (B26), `/CAS0` (B16), `/CE_HI`, `/DTACK`; o Sega Retro bloqueou a leitura automática. As docs locais (`md_rewriter`, `oscr_minimal`) só dão os nomes e as ligações, não a definição elétrica. Próximo: M1 fechada → M2 (esquema conceitual do MD-2, 4× SST39SF040 PLCC-32).

- **Soquete PLCC-32 (2026-11-22)**: o soquete visto no AliExpress é SMD; o footprint é THT (furos 0,8 mm). Candidatos THT achados (não comprados): Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T, 3M 8432-11B1-RK-TP. Diâmetro do pino **não confirmado** (uma referência Preci-Dip dá furo acabado de ~1 mm); o furo de 0,8 mm tende a ficar pequeno. Fase 6 do Famicom (e NES) **não fecha** até: escolher o soquete, ajustar o furo, regerar gerbers e abrir os gerbers num visualizador independente.
- **Soquete PLCC-32 THT (2026-11-22, D36)**: o usuário achou um THT no AliExpress (diâmetro do pino e altura não informados). Tentativa de furo 1,0 mm desfeita; **fica 0,8 mm** (igual ao footprint oficial do KiCad). Famicom e NES v1.1 intactos (DRC 0). Pendente: diâmetro do pino e altura do soquete comprado; fase 6 de Famicom/NES continua exigindo gerbers num visualizador independente.
- **Mega Drive M1/M2 (2026-11-22, D34)**: 4ª fonte (Hardware Book) confere os 64 pinos, zero divergência de pino; `megadrive/docs/pinmap.md` revisado. `megadrive/docs/esquema.md` = esquema conceitual do MD-2 (4× SST39SF040 PLCC-32, 74HCT139, JP1 do `/WE`) **aguarda ⏸ M2**. Pinmap aprovado só condicionalmente pelo usuário.
- **Mega Drive M4 (2026-11-22, D37)**: esquemático do MD-2 sem save gerado por `tools/gen_md.py`, ERC 0, `check_netlist --board md` OK; JP1 aprovado pelo usuário. BOM (`megadrive/docs/bom.md`) e lista de compras (`megadrive/COMPONENTS.md`) em rascunho (preço/estoque PENDENTES). Falta: M5 (layout), footprint definitivo do conector (medir cartucho), soquete PLCC, ⏸ M5.
- **Mega Drive M5 (2026-11-23, D38 a D40)**: contorno 83 × 64 mm, dedos 1,905 × 6,858 mm (online, D43), 2 furos de fixação (Ø 6,75 mm online; usuário mediu 6 mm). `foxcart.kicad_pcb` roteado: DRC 0, 0 ligações abertas, `check_netlist --board md` OK. Receita: `layout_md.py` → `route_md.py prep` → Freerouting → `post_md.sh` (+ ajustes manuais do D40). BOM (`megadrive/fab/bom-v1.0.csv`) e **gerbers/zip gerados** (D41, D42), **nada enviado**. **Aguarda ⏸ fase 6** (aprovação do usuário; pendências em `megadrive/fab/PEDIDO.md`). Tudo ainda **sem commit**.
- **Mega Drive M3 (2026-11-22, D35)**: `_lib/foxcarts.pretty/MD_Edge_64.kicad_mod` provisório (dedo 1,8 × 6,5 mm), gerado por `tools/gen_md_edge.py`. **Não fabricar** até medir um cartucho. Falta: símbolo `MD_Edge_64`, `tools/gen_md.py` (esquemático, M4), `check_netlist --board md`, e o ⏸ M2/M3.
- **Mega Drive, `docs/referencia/megadrive-gravacao.md` (2026-11-22)**: rascunho feito. Os dois gravadores precisam de código novo para SST39SF040 no MD.

- **NES v1.1 prioridade (2026-11-28, D44)**: pinmap e `cic.md` aprovados; placa conferida (DRC/ERC/netlist limpos, zip = PCB). Falta: passo do slot do Turbo Game, CIC, medidas do cartucho real, conferir na tela da JLCPCB se "Gold Fingers" + chanfro 30° aceita HASL (D45), gerbers em visualizador independente, preços da BOM.
- **Famicom v1.1 volta a ser prioridade (2026-11-28, D46 a D48)**: pinmap e layout aprovados (⏸ fases 1 e 5); gerbers conferidos no `gerbonara`; preços pesquisados; componentes serão comprados no AliExpress (`famicom/COMPONENTS.md`). Falta: diâmetro do pino do soquete PLCC (D36), na tela da JLCPCB conferir o preço do chanfro (até +US$ 2,50) e a prévia, aprovação do envio (⏸ fase 6). Pedido conjunto com o shield `oscr_minimal/boards/famicom_nes` v1.0 (D50). NES: CIC = ATtiny13A (D49).

## Como retomar

1. Ler `CLAUDE.md`, `docs/spec.md`, `docs/plan.md`, este arquivo.
2. Seguir a fase 1 do `docs/plan.md`; parar no ⏸ e pedir aprovação do pinmap.

## Pendências do usuário

- **SST39SF040 DIP-32 em fim de vida (D32):** decidido migrar para PLCC-32 em soquete THT (D33). Falta fazer: v1.1 do Famicom e do NES (trocar o footprint da flash, relayout, DRC, gerbers) e o Mega Drive já com PLCC. Conferir preço e estoque do chip PLCC e do soquete em AliExpress, Mercado Livre e LCSC (`docs/referencia/disponibilidade.md`).

- Mega Drive (D30, D31): aprovar `megadrive/docs/pinmap.md` (⏸); opcional: medir um cartucho Mega Drive (dedos, altura da carcaça).

- Medir com paquímetro a espessura da PCB de um cartucho Famicom real (confirmar 1,2 mm).
- Medir o passo do slot de 72 pinos do Turbo Game (distância entre contatos extremos da mesma fileira ÷ 35: 2,50 ou 2,54 mm) e a espessura da repro nos fingers (D29, `docs/referencia/conectores-clones.md`).
- Encomendar (ou não) `oscr_minimal/boards/famicom`.
