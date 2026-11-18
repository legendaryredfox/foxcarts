# Flash SST39SF040 (512 KB, 5 V)

Estado: rascunho de 2026-11-18. Fonte: datasheet **preliminar** SST S71147-02-000 (05/2001), "SST39SF010A / 020A / 040", obtido em cópia de terceiro (`pccomponents.com/datasheets/SILIC-SST39SF040704CWH.pdf`, 22 páginas). O PDF oficial da Microchip (DS20005022C) deu 403. **Reconferir com a versão atual da Microchip antes da fase 6**: valores abaixo podem ter mudado.

## Confirmado no datasheet

- 512K × 8, alimentação única de **5,0 V ±10 %**, E/S compatível TTL. Setores uniformes de **4 KB**.
- Acesso: grau -70 = 70 ns (TCE/TAA), TOE 35 ns, TCHZ/TOHZ 25 ns. Grau -45 = 45 ns.
- Pacotes: PLCC32, TSOP32 e **PDIP32 de 600 mil** (15,24 mm entre fileiras, largo). O mesmo texto só lista a pinagem do PLCC e do TSOP; o desenho do PDIP **não** apareceu na extração: pinos do DIP-32: o símbolo `Memory_Flash:SST39SF040` do KiCad (JEDEC) usa 1=A18, 2=A16, 3=A15, 4=A12, 5–12=A7…A0, 13–15=D0–D2, 16=GND, 17–21=D3–D7, 22=CE, 23=A10, 24=OE, 25=A11, 26=A9, 27=A8, 28=A13, 29=A14, 30=A17, 31=WE (no símbolo chamado PGM), 32=VCC. **Fonte: biblioteca do KiCad, não o datasheet**: conferir no PDF oficial antes da fase 6.
- Sequências (Tabela 4; endereço A14–A0, A15–A18 podem ser alto ou baixo, "mas nenhum outro valor"):

| comando | ciclos |
|---|---|
| Byte-Program | `5555:AA`, `2AAA:55`, `5555:A0`, `endereço:dado` |
| Sector-Erase | `5555:AA`, `2AAA:55`, `5555:80`, `5555:AA`, `2AAA:55`, `SA:30` (SA usa A18–A12) |
| Chip-Erase | `5555:AA`, `2AAA:55`, `5555:80`, `5555:AA`, `2AAA:55`, `5555:10` |
| ID entrada | `5555:AA`, `2AAA:55`, `5555:90` |
| ID saída | `5555:AA`, `2AAA:55`, `5555:F0` (ou `XX:F0`, 1 ciclo) |

- ID (Tabela 1): endereço `0000H` = `BFH` (fabricante); `0001H` = `B7H` (SST39SF040). Nota 5 da Tabela 4: com **A18–A1 = 0**. O ID não persiste sem energia.
- Tempos máximos (Tabela 10): byte-program 20 µs (típico 14 µs); sector-erase 25 ms (típico 18 ms); chip-erase 100 ms; WE# ≥ 40 ns; WE# alto ≥ 30 ns; dados setup 40 ns; endereço hold 30 ns; acesso/saída do ID 150 ns.
- Fim de gravação: Data# Polling (DQ7) ou Toggle (DQ6).
- Endurança: 100 000 ciclos (típico) / 10 000 (mínimo).
- Proteção de dados por software sempre ligada; ignora pulsos de WE#/CE# menores que 5 ns; bloqueia gravação com VDD < 2,5 V.

## Consequências para o cartucho

1. **Traduções de endereço confirmadas** (aritmética do `NES.cpp`): `$9555` com banco 1 → offset `$1555` + `1×$4000` = **`$5555`**; `$AAAA` com banco 0 → offset `$2AAA` = **`$2AAA`**. A flash precisa receber A14 do **banco** (bit 0 do registrador de banco), não da CPU, na janela `$8000–$BFFF`. Isso é exigência de circuito: **A14 da flash vem do latch**, não de CPU A14.
2. Os bits A15–A18 do banco podem ter qualquer valor nos comandos (nota 1 da Tabela 4). Mas A14 em `$5555` precisa ser 1 e em `$2AAA` precisa ser 0: o `NESmaker_Cmd` já escolhe banco 1/0.
3. **Risco no gravador (não editar o `oscr_minimal`; avisar o usuário):** `NESmaker_ID()` entra no modo ID com banco 1 ativo (último `write $C000,$01` do `NESmaker_Cmd`) e lê `$8000/$8001`. Com banco 1, A14 = 1, e a nota 5 do datasheet exige A18–A1 = 0 para ler o ID. Pode ler algo diferente de `0xBFB7` num chip real. A regra do datasheet vale; o resultado real só sai no teste.
4. O DIP é de 600 mil: o soquete DIP-32 tem que ser de 15,24 mm. Conferir se cabe na carcaça (fase 5).
5. A flash fica em CE# sempre selecionada em `/ROMSEL` baixo. Detalhe do circuito: ver `docs/referencia/mapper30.md`.
