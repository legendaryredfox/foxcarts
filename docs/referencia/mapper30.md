# Mapper 30 (UNROM 512): contrato com o gravador

Estado: rascunho de 2026-11-18. Fontes: `oscr_minimal/firmware/oscr/src/cores/NES.cpp` (linhas ~4839–4960) e https://www.nesdev.org/wiki/UNROM_512 (rev. 2025-10-24, lida por subagente; **conferir o texto original antes de fechar a fase 1**).

## Registrador (confirmado no nesdev)

Escrita em `$8000–$FFFF` (submapper 0 sem bit de bateria e submapper 2) ou `$C000–$FFFF` (submapper 0 com bateria, 1, 3, 4):

| bits | função |
|---|---|
| 4–0 | banco PRG de 16 KB em `$8000–$BFFF` (32 bancos = 512 KB); `$C000–$FFFF` fixo no último banco |
| 6–5 | banco CHR-RAM de 8 KB (4 bancos = 32 KB) |
| 7 | espelhamento one-screen: 0 = CIRAM A10 baixo, 1 = alto (submapper 3: H/V) |

Sem PRG-RAM, IRQ ou áudio. Isso confirma o `M CC PPPPP` do `CLAUDE.md`.

## Gravação em flash (confirmado no nesdev e no `NES.cpp`)

- Janela de escrita da flash: `$8000–$BFFF`. Setores de 4 KB em `$8000/$9000/$A000/$B000`. Banco escolhido por escrita em `$C000`.
- Comando: `$C000:01`, `$9555:AA`, `$C000:00`, `$AAAA:55`, `$C000:01`, `$9555:cmd`.
- ID: `FF` (reset), `90`; ler `$8000`/`$8001` = `0xBFB7`; `F0` sai. Programar byte: cmd `A0`, `$C000:banco`, endereço:dado. Apagar setor: cmd `80`, depois `AA/55`, `$C000:banco`, endereço:`30`.
- Verificar lendo duas vezes até o valor certo.
- Código de flash roda da RAM do console; aqui o gravador é externo (OSCR), então não vale.

## Traduções de endereço (confirmado no datasheet)

Endereço interno da flash = `banco × $4000 + offset`. `$9555` com banco 1 → `$5555`; `$AAAA` com banco 0 → `$2AAA`. O datasheet da SST39SF040 exige exatamente `5555H`/`2AAAH` (ver `flash-sst39sf040.md`). **A14 da flash tem que vir do bit 0 do latch de banco**, não da CPU. O nesdev não lista esses endereços; a conta é minha, mas bate com o datasheet.

## Barramento / conflito (PENDENTE)

- nesdev: submapper 1 e 4 = sem bus conflict (necessário para gravar); submapper 2 = com conflict, sem bateria.
- Busca web (2026-11-18): o wiki indica esquema autogravável com **meia 74LS139** (CPU A14 e R/W na entrada), mas a página lida **não** descreve o circuito; um fórum afirma que o 74LS139 esconde escritas em `$C000–$FFFF` da flash. Nada disso foi confirmado com esquemático. **PENDENTE**: o circuito vai ser **derivado do contrato** (seção abaixo) e revisado na fase 2.
- `famicart` e `FC-AOROM-UNROM` **não** são UNROM-512 autogravável: gravam a flash por Arduino/programador externo. Servem como referência de decodificação, não do modo autogravável.

## Requisitos de circuito derivados (para a fase 2)

1. Flash `/WE` = ativo só com R/W baixo, `/ROMSEL` baixo e **CPU A14 = 0** (janela `$8000–$BFFF`); escrita em `$C000–$FFFF` vai só ao latch.
2. Latch (`$8000–$FFFF`, escrita com `/ROMSEL`+R/W): D0–D4 = A14–A18 da flash; D5–D6 = A13–A14 da CHR-RAM; D7 = espelhamento. Sem conflito de barramento (a flash não pode dirigir o barramento durante a escrita).
3. A14 da flash = Q0 do latch na janela `$8000–$BFFF`; na janela `$C000–$FFFF` o banco é fixo no último (A14–A18 = 1). Isso exige um mux ou lógica por CPU A14: **desenhar na fase 2**.
4. Detalhe aberto: a flash lê o ID só com A18–A1 = 0 (ver `flash-sst39sf040.md`).

## Espelhamento

nesdev: placa pode ser H, V, 1-screen (escolha da metade) ou 4-screen por solda. Decisão D8: bit 7 + jumper H/V fixo; confirmar que 1-screen comandado e H/V fixo cabem sem chip extra.
