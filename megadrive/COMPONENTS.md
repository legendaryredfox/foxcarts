# Componentes a comprar, foxcarts Mega Drive MD-2 sem save v1.0 (rascunho)

Gerado de `megadrive/docs/bom.md` (atualizado em 2026-11-23, layout roteado, DRC 0). **Não compre em quantidade antes de a placa ser aprovada na fase 6 e de você conferir o soquete PLCC (D36) e o furo/dedo.** Preço e estoque em reais: **PENDENTE**.

## Circuitos integrados

| Ref | Peça | Pacote | Por cartucho | Lote de 5 | Observação |
|---|---|---|---|---|---|
| U1–U4 | **SST39SF040-70-4C-NHE** (flash 512 KB, 5 V) | PLCC-32 | 4 | 20 | Dois pares de 8 bits em paralelo (2 MB). ID `0xBFB7`. AT29C040A **não** serve. O anúncio do AliExpress pode ser remarcado: teste o ID |
| U5 | **74HCT139** | DIP-16 | 1 | 5 | Compre 74**HCT**, não 74HC (níveis). 74HC139 só conferindo os níveis |

## Soquetes

| Para | Soquete | Por cartucho | Lote de 5 |
|---|---|---|---|
| U1–U4 | **PLCC-32 de furo passante**, passo 2,54 mm, 2 × 7 + 2 × 9 (Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T, 3M 8432-11B1-RK-TP). **Não** o SMD de lâminas dobradas. **Confira passo e diâmetro do pino** | 4 | 20 |
| U5 | DIP-16 (opcional) | 1 | 5 |

Para tirar o chip do soquete PLCC: **extrator de PLCC**. Altura do soquete contra a carcaça: **PENDENTE**.

## Passivos e sem peça

| Ref | Peça | Por cartucho | Lote de 5 |
|---|---|---|---|
| C1–C5 | Capacitor cerâmico de 100 nF, 5 V ou mais, passo 5,00 mm | 5 | 25 |
| JP1 | Jumper de solda de 3 vias (pads na PCB). **Feche um lado ao montar** | 0 | 0 |
| J1 | Dedos de borda de 64 contatos (na PCB, 1,6 mm, 83 × 64 mm) | 0 | 0 |
