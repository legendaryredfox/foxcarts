# Esquemático NES (rascunho de 2026-11-21)

Arquivo: `nes/hardware-v1.0/foxcart.kicad_sch`, gerado por `tools/gen_nes.py` a partir do esquemático do Famicom (`famicom/hardware-v1.0/foxcart.kicad_sch`).

## Igual ao Famicom

Flash SST39SF040 (U1), CHR-RAM 62256 (U2), latch 74HCT273 (U3), decodificador 74HCT139 (U4), 2× 74HCT32 (U5, U6), jumpers JP1/JP2 de espelhamento, capacitores C1–C6. Mesma lógica do mapper 30 autogravável (`famicom/docs/esquema-conceitual.md`, `docs/referencia/mapper30.md`). Os nomes das redes são os mesmos; só mudam os pinos do conector (J1).

## Diferente do Famicom

| Item | NES |
|---|---|
| J1 | `NES_Edge_72` (72 pinos, passo 2,50 mm), pinagem em `nes/docs/pinmap.md`. +5V no pino 36; GND nos pinos 1 (driver) e 72 (passivo, mesma rede) |
| Pinos sem ligação | `/IRQ` (15), EXP0–EXP9, `SYSTEM CLK` (37), `M2` (38). Sem áudio de expansão na fase 1 (no Famicom ligava os pinos 45/46, D-P2) |
| `CIRAM /CE` (57) e `PPU /A13` (58) | Mesma rede `PPU_nA13`, como no `nes-cnrom` |
| CIC | U7 (CIC original, soquete DIP-16) e U8 (ATtiny13A, soquete DIP-8) nas mesmas redes `CIC_TOPAK` (34), `CIC_TOMB` (35), `CIC_CLK` (71), `CIC_RST` (70). **Só um montado por vez.** C7/C8: 100 nF para cada um. Ver `nes/docs/cic.md` |

## Pendente

- Aprovação do usuário do `pinmap.md` e do `cic.md` (⏸).
- U8: o pino 1 (`RESET`) e o pino 3 (LED de status) ficam sem ligação; o ATtiny é programado **fora do cartucho** (Arduino como ISP). Se o usuário quiser programar no cartucho, acrescentar um cabeçalho ISP (decidir).
- Pino 4 do CIC (`LOCK_KEY`) e pino 3 (`SEED`) em GND: pelo `nes-cnrom`; a nesdev confirma só o pino 4 como seletor lock/key. Conferir o `SEED` no datasheet/forum.
- Layout (fase 5 equivalente): contorno de `NES-EWROM-01` (a levantar em `nes/docs/contorno.md`), espessura 1,2 mm a confirmar (D-N3), componentes altos contra a carcaça.
- BOM, montagem e teste do NES: ainda não escritos.
