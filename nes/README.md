# foxcarts NES (72 pinos)

Estado (2026-11-21): **layout roteado em rascunho** (DRC 0 violações, 0 ligações abertas, paridade com o esquemático OK, 100 × 78,1 mm). Gerbers e renders gerados, **nada enviado à fabricação**. Faltam: aprovação do pinmap/CIC, medidas de um cartucho NES real e revisão do usuário.

- `docs/pinmap.md`: pinagem do conector de 72 pinos (fonte da verdade; 3 fontes concordam; aprovado pelo usuário em 2026-11-28, D44).
- `docs/cic.md`: ligações do CIC (original DIP-16 em soquete **ou** clone ATtiny13A em soquete, um por vez; D-N1).
- `docs/contorno.md`: contorno proposto (D25), a confirmar num cartucho real.
- `docs/esquema.md`: como o esquemático NES deriva do Famicom e o que é novo.
- `COMPONENTS.md`: lista de compras (ICs, soquetes, passivos).
- `docs/bom.md`, `docs/montagem.md`, `docs/teste.md`: rascunhos; `fab/`: gerbers, BOM e `PEDIDO.md` (não enviado).
- `hardware-v1.0/foxcart.kicad_pcb`: layout (reconstruir com `sh tools/build_board.sh nes`; roteamento novo: ver D27).
- `hardware-v1.0/foxcart.kicad_sch`: esquemático (ERC 0 violações; `python3 -I tools/check_netlist.py --board nes` OK).

O esquemático é **gerado** por `tools/gen_nes.py` a partir do esquemático do Famicom e do `pinmap.md` (não editar o `.kicad_sch` à mão sem atualizar o script, ou a próxima geração apaga a edição).
