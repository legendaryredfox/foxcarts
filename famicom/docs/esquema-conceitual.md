# Esquema conceitual (fase 2): rascunho de 2026-11-18

Derivado do contrato em `docs/referencia/mapper30.md` e do datasheet em `docs/referencia/flash-sst39sf040.md`. **Nenhum esquemático real da UNROM-512 autogravável foi encontrado**: este circuito é projeto próprio, a validar em simulação mental, no `famicart`/OSCR e, no fim, em hardware. Nada aqui foi testado.

## Blocos

```
 conector 60p ──┬─ CPU A0–A13 ─────────────────────────► flash A0–A13
                ├─ CPU A14 ──┬──────────────────────────► 139 (B), 32 (OR)
                ├─ R/W ──────┼──► 139 (A)
                ├─ /ROMSEL ──┴──► 139 (/E), flash /CE
                ├─ CPU D0–D7 ◄──► flash DQ0–7, latch D0–D7
                │
                │   74HCT139 (meia 1): /E=/ROMSEL, A=R/W, B=CPU A14
                │       Y0 (escrita $8000–$BFFF) ─► flash /WE
                │       Y2 (escrita $C000–$FFFF) ─► CLK do latch (borda de subida)
                │   74HCT139 (meia 2): /E=/ROMSEL, A=R/W, B=GND
                │       Y1 (leitura $8000–$FFFF) ─► flash /OE
                │
                │   74HCT273 (latch): Q0–Q4 banco PRG, Q5–Q6 banco CHR, Q7 espelhamento
                │   2× 74HCT32: A14f..A18f = Qn OR CPU A14   (A14=1 ⇒ banco fixo = 1…1)
                │
                ├─ PPU A0–A12 ──────────────────────────► SRAM A0–A12
                ├─ Q5,Q6 ──────────────────────────────► SRAM A13,A14
                ├─ PPU A13 (pino 56) ──► SRAM /CE        (CHR-RAM só em $0000–$1FFF)
                ├─ PPU /RD (17) ───────► SRAM /OE
                ├─ PPU /WR (47) ───────► SRAM /WE
                ├─ PPU D0–D7 ◄──► SRAM I/O
                ├─ PPU /A13 (49) ──────► CIRAM /CE (48)  (ligação direta)
                └─ CIRAM A10 (18) ◄── jumper de solda: PPU A10 | PPU A11 | Q7
```

## Escolhas e motivos

- **Uma 74HCT139 faz toda a decodificação.** Meia 1 separa escrita na janela da flash (`/WE`) de escrita no registrador (CLK do latch); meia 2 dá `/OE` só em leitura. Assim `/OE` fica alto em toda escrita: sem *bus conflict* e a flash não é inibida. (O datasheet inibe escrita com `/OE` baixo.)
- **Latch 74HCT273** (DIP-20, `/MR` em +5V), clock na **subida** de `Y2`, que ocorre quando `/ROMSEL` sobe (fim do ciclo, dado ainda válido). **PENDENTE:** conferir o hold do dado na CPU do Famicom (fase 2, nesdev "CPU memory map / timing"). A 74HC377 (DIP-20) é alternativa.
- **Escritas em `$C000–$FFFF` nunca chegam à flash**: `Y0` só desce com A14 = 0. É isso que o `NES.cpp` assume ao escrever `$C000` para trocar de banco.
- **Banco fixo**: com CPU A14 = 1, A14f–A18f = 1 pelo OR. Com A14 = 0, A14f–A18f = Q0–Q4. A14f = Q0 na janela com A14 = 0 ⇒ o `$9555` com banco 1 chega à flash como `$5555` e o `$AAAA` com banco 0 como `$2AAA` (conferido no datasheet).
- **74HCT, não 74HC**: o CPU do console tem saída de nível TTL; o datasheet da 74HC exige VIH ≈ 3,5 V em 5 V, que a saída TTL não garante. HCT aceita 2,0 V. Reconferir nos datasheets na fase 4. Alternativa de disponibilidade: 74HC onde o sinal já vem de CMOS (nenhum aqui).
- **Flash `/CE` = `/ROMSEL`**: só ativa em `$8000–$FFFF` e economiza corrente. A alternativa (`/CE` em GND) também funciona e é mais simples; **escolher na fase 4**.
- **CIRAM**: pino 48 ligado ao 49 como na maioria das placas; nada de lógica extra. O jumper tripolar escolhe vertical, horizontal ou 1-screen pelo `Q7` (D8 do `decisoes.md`). Falta decidir o sentido de `Q7` para 1-screen (nesdev: 0 = metade baixa).
- **CHR-RAM**: 62256 (32 KB), banco pelo `Q5/Q6` em A13/A14. `/CE` = PPU A13: fora de `$0000–$1FFF` a SRAM fica desligada.
- **Áudio**: pino 45 ligado a 46 (D-P2, PENDENTE). **IRQ**: sem ligação.

## Lista de CIs (todos DIP)

| ref | CI | pacote | quantidade | alternativa equivalente |
|---|---|---|---|---|
| U1 | SST39SF040-70-4C-PH (flash) | PDIP-32 600 mil, em soquete | 1 | outra 39SF040 de qualquer fabricante; AT29C040A não (comandos diferentes) |
| U2 | 62256 (ex.: AS6C62256-55PCN) | DIP-28 | 1 | CY62256, HM62256 |
| U3 | 74HCT273 | DIP-20 | 1 | 74HC273 + conferir níveis; 74HCT377 |
| U4 | 74HCT139 | DIP-16 | 1 | 74HC139 (conferir níveis) |
| U5, U6 | 74HCT32 | DIP-14 | 2 (5 de 8 portas usadas) | 74HC32 |
| C1–C6 | 100 nF cerâmico | THT | 6 | |
| SW/J | jumpers de solda: espelhamento (3 vias), CIRAM, extras DNP | | | |

Preço e fornecedores: **PENDENTE** (não inventei valores; consultar DigiKey/Mouser/LCSC/AliExpress na fase 2 com a ferramenta do MCP ou manualmente).

## Pontos abertos (decidir antes da fase 3)

1. **Área (verificada, 2026-11-18):** contorno de `vendor/NES-Famicom-Cartridge-Dimensions/HVC-CNROM-256K-01` (arquivo `.kicad_pcb`, Edge.Cuts): 90,0 × 56,8 mm. Corpo de 90 × 46,1 mm (y de 80,9 a 127,0) mais aba dos contatos de 78,4 × 10,7 mm. Entalhes/furos em y = 101,8–103,8 (x = 82–93, 124,5–134,5 e 161–172) dividem o corpo em duas faixas: **20,9 mm** (topo) e **23,2 mm** (abaixo), cada uma com 90 mm de largura.
   Estimativa de ocupação (comprimento nominal pelo número de pinos × 2,54 mm, sem margens): flash DIP-32 600 mil ≈ 41 × 18 mm; SRAM DIP-28 600 mil ≈ 36 × 18 mm; juntas ≈ 77 mm. Cabem lado a lado na faixa de 20,9 mm (sobram ≈ 13 mm no comprimento, só se os entalhes não atrapalharem). DIP-20, DIP-16 e 2× DIP-14 (≈ 25 + 20 + 18 + 18 mm, 8 mm de largura) cabem na outra faixa. **Apertado, mas sem inviabilizar.** Roteamento em 2 camadas sem ver o layout: risco médio.
   **PENDENTE:** altura máxima e vão interno da carcaça. Soquete + flash chegam a ≈ 12–13 mm de altura; a carcaça original tem 1,7 cm de espessura externa (Wikipedia, citada no CLAUDE.md), o interior é menor. Sem medida real, não dá para fechar. Usar a 62256 sem soquete reduz a altura.
2. Tempo de acesso da leitura: percurso A14 → OR → flash A14f–A18f + 70 ns da flash contra o ciclo do 6502. **PENDENTE** com números de datasheet das HCT e do console.
3. Hold do dado no clock do latch (acima).
4. Mappers 0/2/3/7 sem custo (F8): o mapper 2 (UNROM) é quase subconjunto do hardware (latch em D0–D3), mas a regra `Q7`/`Q5/Q6`/conflito exige análise. Não adicionar chip. Deixar para depois da aprovação deste bloco.
5. Pinos 31, 45, 46 (D-P1/D-P2): dependem de medição.
