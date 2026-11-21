# foxcarts NES (72 pinos)

Estado (2026-11-21): **fase 9 em andamento. Footprint e esquemático feitos (rascunho); sem layout, sem PCB, nada fabricado.**

- `docs/pinmap.md`: pinagem do conector de 72 pinos (fonte da verdade; 3 fontes concordam; aguarda aprovação do usuário).
- `docs/cic.md`: ligações do CIC (original DIP-16 em soquete **ou** clone ATtiny13A em soquete, um por vez; D-N1).
- `docs/contorno.md`: contorno proposto (D25), a confirmar num cartucho real.
- `docs/esquema.md`: como o esquemático NES deriva do Famicom e o que é novo.
- `hardware-v1.0/foxcart.kicad_sch`: esquemático (ERC 0 violações; `python3 -I tools/check_netlist.py --board nes` OK).

O esquemático é **gerado** por `tools/gen_nes.py` a partir do esquemático do Famicom e do `pinmap.md` (não editar o `.kicad_sch` à mão sem atualizar o script, ou a próxima geração apaga a edição).
