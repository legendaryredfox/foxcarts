# Continuação: estado atual e como retomar

Atualizado: 2026-11-18.

## Estado

- **Fase 0 concluída** (sem commit ainda): `git init` feito, pesquisa em `docs/historico/`, `docs/decisoes.md`, `.gitignore`, clones em `vendor/` (ignorado pelo git).
- **Fase 1 em andamento**: `famicom/docs/pinmap.md` (rascunho, 3 fontes) e `docs/referencia/mapper30.md` (rascunho) feitos. `docs/referencia/flash-sst39sf040.md` feito (datasheet preliminar de terceiro; reconferir no oficial). Falta: pinos do DIP-32 (PENDENTE), circuito autogravável (sem esquemático real; derivar na fase 2), aprovação do usuário. Risco anotado: `NESmaker_ID()` lê o ID com A14=1.

- **Fase 2 em andamento**: `famicom/docs/esquema-conceitual.md` (rascunho). Commit d81314d cobre as fases 0–1. Área da PCB conferida (cabe, apertado); falta o usuário aprovar o bloco e medir carcaça/cartucho.

- **Fase 3 em andamento**: `_lib/foxcards.pretty` (fingers + DIPs + jumpers) e `famicom/docs/contorno.md` prontos. Falta: SRAM sem soquete, furos da carcaça (medir), aprovação do usuário.

- **Fase 4 concluída em rascunho**: `famicom/hardware-v1.0/foxcard.kicad_sch` (J1, U1–U6, C1–C6, JP1, JP2), ERC 0 erros/0 avisos, `tools/check_netlist.py` OK (testado com netlist adulterada: detecta). Falta: render visual do esquema (rótulos sobrepostos?), revisão do usuário, fase 5.

## Como retomar

1. Ler `CLAUDE.md`, `docs/spec.md`, `docs/plan.md`, este arquivo.
2. Seguir a fase 1 do `docs/plan.md`; parar no ⏸ e pedir aprovação do pinmap.

## Pendências do usuário

- Medir com paquímetro a espessura da PCB de um cartucho Famicom real (confirmar 1,2 mm).
- Decidir se o gravador Uno também vira shield KiCad (plano G0) ou só protoboard/perfurada. Registrado no plano: as duas formas.
- Encomendar (ou não) `oscr_minimal/boards/famicom`.
