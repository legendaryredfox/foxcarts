# Componentes a comprar, foxcarts NES v1.1

Gerado de `docs/bom.md` e `fab/bom-v1.1.csv` (2026-11-21). **Preço, fornecedor e estoque: PENDENTE** (nada foi consultado em AliExpress, Mercado Livre ou LCSC; ver `docs/referencia/disponibilidade.md`). Flash em PLCC-32 com soquete de furo passante (D33).

## Circuitos integrados

| Ref | Peça | Pacote | Por cartucho | Lote de 5 | Observação |
|---|---|---|---|---|---|
| U1 | **SST39SF040-70-4C-NHE** (flash 512 KB, 5 V) | PLCC-32 | 1 | 5 | O DIP-32 está em fim de vida (D32). ID `0xBFB7`. AT29C040A **não** serve |
| U2 | **62256** SRAM 32 KB (CHR-RAM), ex. AS6C62256-55PCN | DIP-28 de 600 mil | 1 | 5 | Alternativas: CY62256, HM62256 |
| U3 | **74HCT273** | DIP-20 | 1 | 5 | Alternativa: 74HCT377 (conferir) |
| U4 | **74HCT139** | DIP-16 | 1 | 5 | 74HC139 só conferindo os níveis |
| U5, U6 | **74HCT32** | DIP-14 | 2 | 10 | 74HC32 só conferindo os níveis |
| U7 **ou** U8 | CIC (ver abaixo) | DIP-16 ou DIP-8 | **1 dos dois** | 5 | Nunca os dois montados (D-N1) |

**CIC, escolher um por cartucho:**

| Opção | Peça | Pacote | Observação |
|---|---|---|---|
| U7 | CIC original: 3193 / 6113 (NTSC), 3197 / 3195 (PAL), 3196 (Ásia) | DIP-16 | Aproveitado de outro cartucho. Conferir a região do console |
| U8 | **ATtiny13A-PU** com firmware de CIC (krikzz/avrciczz) | DIP-8 | Programar fora do cartucho (Arduino como ISP). Firmware não é redistribuído aqui; licença não conferida |

Compre 74**HCT**, não 74HC. Leve 1 ou 2 unidades a mais de cada, principalmente da flash e do CIC.

## Soquetes

| Para | Soquete | Por cartucho | Lote de 5 |
|---|---|---|---|
| U1 | **PLCC-32 de furo passante** (Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T ou Winslow WPLCC032-T3RC) | 1 | 5 |
| U2 | DIP-28 de 600 mil | 1 | 5 |
| U3 | DIP-20 | 1 | 5 |
| U4 | DIP-16 | 1 | 5 |
| U7 | DIP-16 (só se usar o CIC original) | 0 ou 1 | 0 a 5 |
| U8 | DIP-8 (só se usar o ATtiny13A) | 0 ou 1 | 0 a 5 |
| U5, U6 | DIP-14 | 2 | 10 |

Para tirar o chip do soquete PLCC: **extrator de PLCC**. Altura dos soquetes contra a carcaça: **PENDENTE** (D-N3).

## Passivos e sem peça

| Ref | Peça | Por cartucho | Lote de 5 |
|---|---|---|---|
| C1–C8 | Capacitor cerâmico de 100 nF, passo 5 mm | 8 | 40 |
| JP1, JP2 | Jumpers de solda (pads na PCB) | 0 | 0 |
| J1 | Fingers de borda de 72 pinos (na PCB) | 0 | 0 |
