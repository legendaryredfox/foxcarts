# Componentes a comprar, foxcarts Famicom v1.1

Gerado de `docs/bom.md` e `fab/bom-v1.1.csv` (2026-11-21). **Preço, fornecedor e estoque: PENDENTE** (nada foi consultado em AliExpress, Mercado Livre ou LCSC; ver `docs/referencia/disponibilidade.md`). Flash em PLCC-32 com soquete de furo passante (D33).

## Circuitos integrados

| Ref | Peça | Pacote | Por cartucho | Lote de 5 | Observação |
|---|---|---|---|---|---|
| U1 | **SST39SF040-70-4C-NHE** (flash 512 KB, 5 V) | PLCC-32 | 1 | 5 | O DIP-32 está em fim de vida (D32). ID `0xBFB7`. AT29C040A **não** serve (comandos diferentes) |
| U2 | **62256** SRAM 32 KB (CHR-RAM), ex. AS6C62256-55PCN | DIP-28 de 600 mil | 1 | 5 | Alternativas: CY62256, HM62256 |
| U3 | **74HCT273** | DIP-20 | 1 | 5 | Alternativa: 74HCT377 (conferir pinagem e clock). 74HC273 puro não, sem conferir os níveis |
| U4 | **74HCT139** | DIP-16 | 1 | 5 | 74HC139 só conferindo os níveis de entrada |
| U5, U6 | **74HCT32** | DIP-14 | 2 | 10 | 74HC32 só conferindo os níveis |

Compre 74**HCT**, não 74HC. Leve 1 ou 2 unidades a mais de cada, principalmente da flash.

## Soquetes

| Para | Soquete | Por cartucho | Lote de 5 |
|---|---|---|---|
| U1 | **PLCC-32 de furo passante** (Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T ou Winslow WPLCC032-T3RC) | 1 | 5 |
| U2 | DIP-28 de 600 mil | 1 | 5 |
| U3 | DIP-20 | 1 | 5 |
| U4 | DIP-16 | 1 | 5 |
| U5, U6 | DIP-14 | 2 | 10 |

Para tirar o chip do soquete PLCC: **extrator de PLCC**. Altura do soquete contra a carcaça: **PENDENTE**.

## Passivos e sem peça

| Ref | Peça | Por cartucho | Lote de 5 |
|---|---|---|---|
| C1–C6 | Capacitor cerâmico de 100 nF, 5 V ou mais, passo 5,00 mm | 6 | 30 |
| JP1, JP2 | Jumpers de solda (pads na PCB) | 0 | 0 |
| J1 | Fingers de borda de 60 pinos (na PCB) | 0 | 0 |
