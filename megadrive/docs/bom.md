# BOM, foxcarts Mega Drive MD-2 sem save v1.0

Atualizada em 2026-11-23 com o layout roteado (M5, D38 a D40: PCB 83 × 64 mm, 1,6 mm, DRC 0, `check_netlist --board md` OK). CSV: `megadrive/fab/bom-v1.0.csv`. **Ainda provisórios:** furo de fixação Ø 6,75 mm (dado online; o usuário mediu 6 mm) e soquete PLCC (D36). **Preço e estoque em reais: PENDENTE** (disponibilidade vence preço, CLAUDE.md seção 1; duas fontes por linha quando houver). Lista de compras: `megadrive/COMPONENTS.md`.

Tudo THT. Sem componente SMD. Sem bateria nem save nesta variante.

| Ref | Peça | Qtd | Pacote | Soquete | Alternativa equivalente | Observação |
|---|---|---|---|---|---|---|
| U1, U3 | SST39SF040-70-4C-NHE (flash 512 KB, 5 V), **byte baixo** (D0–D7) | 2 | PLCC-32 | PLCC-32 de furo passante (D33): Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T, 3M 8432-11B1-RK-TP ou o do AliExpress que o usuário achou (**diâmetro do pino e altura PENDENTES**, D36) | outra 39SF040 PLCC de qualquer fabricante; AT29C040A **não** (comandos diferentes) | ID `0xBFB7` por chip (repetido nas duas metades do barramento). U1 = par 0, U3 = par 1 |
| U2, U4 | SST39SF040-70-4C-NHE, **byte alto** (D8–D15) | 2 | PLCC-32 | idem | idem | U2 = par 0, U4 = par 1. `/WE` pelo JP1 |
| U5 | 74HCT139 | 1 | DIP-16 300 mil | DIP-16 (opcional) | 74HC139: só conferindo os níveis de entrada | Decodifica `/CE0` + A20 + A21. Só metade usada. Atraso do 74HCT139 contra o tempo de acesso do 68000: **PENDENTE** (datasheet) |
| C1–C5 | 100 nF cerâmico, 5 V ou mais | 5 | THT, passo 5,00 mm, disco até 5,0 × 2,5 mm | | multicamada ou disco, qualquer fabricante | 1 por CI (U1–U5), junto ao VCC |
| JP1 | Jumper de solda de 3 vias (`/WE` do byte alto) | 1 | Pads na PCB | | gota de solda ou fio | **Fechar um lado ao montar**: 1–2 = `/UWR` (padrão), 3–2 = `/LWR` (para o `md_rewriter`, que não liga `/UWR`). Sem fechar, `/WE` dos chips de byte alto fica solto |
| J1 | Dedos de borda, 64 contatos (32 por face) | 1 | Na PCB | | | Sem peça. Placa de 1,6 mm, 83 × 64 mm. Dedo 1,905 × 6,858 mm (dado online, D43) |
| H1, H2 | Furos de fixação Ø 6,75 mm, não galvanizados | 2 | Na PCB | | | Sem peça. Distância de 70 mm (smdCart), 33 mm acima da borda dos dedos (usuário) |

**Totais de soquetes:** 4× PLCC-32 THT, 1× DIP-16 (opcional).

## Por lote de 5 cartuchos

| Item | Por cartucho | Lote de 5 | Observação |
|---|---|---|---|
| SST39SF040-70-4C-NHE (PLCC-32) | 4 | 20 | Leve 2 a mais para testes de ID |
| Soquete PLCC-32 THT | 4 | 20 | Extrator de PLCC para trocar chip |
| 74HCT139 | 1 | 5 | |
| Soquete DIP-16 | 1 | 5 | opcional |
| Capacitor 100 nF | 5 | 25 | |

## Preço e disponibilidade

- **Snapshot do usuário (2026-11-22):** AliExpress, anúncio "SST39SF040-70-4C-NHE PLCC32": R$ 58,79 por 10 peças mais cerca de R$ 12,11 de imposto estimado (~R$ 7 por chip); 453 em estoque; lote de 10, 20, 50 ou 100. O anúncio diz "Manufactured by HONGXUNFENG" (não é a Microchip/SST): **possível remarcado**. Conferir `flashid` de cada chip antes de soldar o soquete.
- **Digi-Key / eBay (snapshot de `docs/referencia/disponibilidade.md`, 2026-11-21):** PLCC a cerca de US$ 2,3; sem frete nem imposto.
- Um MD-2 usa **4 chips**: ~R$ 28 só de flash pelo preço do AliExpress. Soquetes, 74HCT139 e capacitores: **PENDENTE**.

## Pendências

- Soquete PLCC THT: escolha, diâmetro do pino e altura (a altura do soquete tem que caber na carcaça; a PCB já está em 83 × 64 mm por medida do usuário, `medidas.md`).
- Estoque e preço no Brasil de 74HCT139, soquete DIP-16 e soquetes PLCC.
- Fase M6 (gerbers, zip, `PEDIDO.md`): só depois da aprovação do usuário.
