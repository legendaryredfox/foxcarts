# BOM, foxcarts NES v1.1 (rascunho; flash em PLCC-32, D33)

Gerada a partir do esquemático (`nes/hardware-v1.0/foxcart.kicad_sch`). Preço e fornecedor: **PENDENTE** (disponibilidade vence preço, CLAUDE.md seção 1). Tudo THT.

| Ref | Peça | Qtd | Pacote / soquete | Alternativa | Observação |
|---|---|---|---|---|---|
| U1 | SST39SF040-70-4C-NHE (flash 512 KB, 5 V, PLCC-32) | 1 | PLCC-32 em soquete PLCC-32 THT (Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T ou Winslow WPLCC032-T3RC) | Outra 39SF040 PLCC; AT29C040A **não** (o DIP-32 está em fim de vida, D32) | ID `0xBFB7` |
| U2 | 62256 (CHR-RAM 32 KB), ex. AS6C62256-55PCN | 1 | DIP-28 600 mil, soquete | CY62256, HM62256 | |
| U3 | 74HCT273 | 1 | DIP-20, soquete | 74HCT377 (conferir) | |
| U4 | 74HCT139 | 1 | DIP-16, soquete | 74HC139 só conferindo níveis | |
| U5, U6 | 74HCT32 | 2 | DIP-14, soquete | 74HC32 só conferindo níveis | |
| U7 | CIC 3193 / 6113 (NTSC), 3197 / 3195 (PAL), 3196 (Ásia) | 0 ou 1 | DIP-16, soquete DIP-16 | Clone em U8 | **Opcional**: só um de U7/U8 montado (D-N1). CIC original aproveitado de outro cartucho. Soquete previsto na placa |
| U8 | ATtiny13A-PU com firmware de CIC (krikzz/avrciczz) | 0 ou 1 | DIP-8, soquete DIP-8 | CIC original em U7 | **Opcional**, ver U7. Firmware não é redistribuído aqui; programar fora do cartucho (Arduino como ISP); licença do firmware não conferida |
| C1–C8 | 100 nF cerâmico | 8 | THT, passo 5 mm | | Um por CI, junto ao VCC (C7/C8 do CIC/ATtiny) |
| JP1 | Jumper de solda 3 vias (espelhamento) | 1 | Pads na PCB | | Sem peça |
| JP2 | Jumper de solda 2 vias (1-screen por Q7) | 1 | Pads na PCB | | Sem peça |
| J1 | Fingers de borda 72 pinos | 1 | Na PCB | | Sem peça |

Soquetes: 1× PLCC-32 THT, 1× DIP-28 600 mil, 1× DIP-20, 2× DIP-16 (U4 e U7), 2× DIP-14, 1× DIP-8.

**PENDENTE:** altura total contra a carcaça NES (D-N3); conferir a pinagem e a região do CIC original contra o console de destino.
