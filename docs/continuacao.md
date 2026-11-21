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

- **G0 (gravador Uno), 2026-11-21**: TommyPROM clonado em `vendor/` (sem licença no clone, D21: não redistribuir), mapa de ligações Uno → 2× 74HC595 → DIP-32 extraído do código, guia de protoboard em `tools/gravador_uno/README.md` (rascunho, nada montado). Falta: datasheet oficial da flash (pinout/tempos), shield KiCad, montar e gravar/ler de verdade, medir o tempo.

## Como retomar

1. Ler `CLAUDE.md`, `docs/spec.md`, `docs/plan.md`, este arquivo.
2. Seguir a fase 1 do `docs/plan.md`; parar no ⏸ e pedir aprovação do pinmap.

## Pendências do usuário

- Medir com paquímetro a espessura da PCB de um cartucho Famicom real (confirmar 1,2 mm).
- Decidir se o gravador Uno também vira shield KiCad (plano G0) ou só protoboard/perfurada. Registrado no plano: as duas formas.
- Encomendar (ou não) `oscr_minimal/boards/famicom`.
