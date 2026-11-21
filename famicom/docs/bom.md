# BOM, foxcarts Famicom v1.1

CSV gerado do esquemático: `fab/bom-v1.1.csv`. Esta tabela acrescenta pacote físico e alternativas. **Preço e fornecedor: PENDENTE** (não foram consultados; a regra do projeto é que disponibilidade vence preço, CLAUDE.md seção 1, então vale conferir mais de um fornecedor por linha).

Tudo THT. Sem componente SMD.

| Ref | Peça | Qtd | Pacote | Soquete | Alternativa equivalente | Observação |
|---|---|---|---|---|---|---|
| U1 | SST39SF040-70-4C-NHE (flash 512 KB, 5 V, **PLCC-32**; D33) | 1 | PLCC-32 em soquete PLCC-32 THT (Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T ou Winslow WPLCC032-T3RC) | outra 39SF040 PLCC de qualquer fabricante (o DIP-32 está em fim de vida, D32) | Outra 39SF040 de qualquer fabricante. AT29C040A **não** (comandos diferentes) | ID `0xBFB7`. Soquete decidido (CLAUDE.md seção 1) |
| U2 | 62256 (SRAM 32 KB, CHR-RAM), ex. AS6C62256-55PCN | 1 | DIP-28 600 mil | DIP-28 600 mil | CY62256, HM62256 | O footprint do projeto tem soquete; dá para soldar direto para ganhar altura |
| U3 | 74HCT273 | 1 | DIP-20 300 mil | DIP-20 | 74HCT377 (conferir pinagem e clock antes) | 74HC273 puro **não** serve sem checar os níveis (esquema-conceitual) |
| U4 | 74HCT139 | 1 | DIP-16 300 mil | DIP-16 | 74HC139: só conferindo níveis de entrada | Decodificador único do mapper |
| U5, U6 | 74HCT32 | 2 | DIP-14 300 mil | DIP-14 | 74HC32: só conferindo níveis | 5 de 8 portas usadas no conjunto |
| C1–C6 | 100 nF cerâmico, 5 V ou mais | 6 | THT, passo 5,00 mm, disco até 5,0 × 2,5 mm | | Multicamada ou disco, qualquer fabricante | 1 por CI, junto ao VCC |
| JP1 | Jumper de solda 3 vias (espelhamento V/H/1-screen) | 1 | Pads na PCB | | Fio ou gota de solda | Sem peça |
| JP2 | Jumper de solda 2 vias (1-screen por Q7) | 1 | Pads na PCB | | Idem | Sem peça |
| J1 | Fingers de borda, 60 pinos | 1 | Na PCB | | | Sem peça |

Totais de soquetes: 1× PLCC-32, 1× DIP-28, 1× DIP-20, 1× DIP-16, 2× DIP-14.

**PENDENTE (altura):** soquete + flash chegam a ≈ 12–13 mm; o vão interno da carcaça não foi medido (D-contorno, `esquema-conceitual.md`). Conferir com a carcaça real antes de comprar os soquetes altos.
