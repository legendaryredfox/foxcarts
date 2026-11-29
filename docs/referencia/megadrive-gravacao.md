# Mega Drive: gravação em flash (fase M1, rascunho)

Rascunho de 2026-11-22. **Só leitura das docs e do código dos repositórios irmãos** (`~/development/hardware/md_rewriter` e `oscr_minimal`, somente leitura). Nada foi testado em hardware. Onde não há fonte, está marcado PENDENTE.

## O que os gravadores fazem hoje

| Gravador | SST39SF040 no Mega Drive | Fonte |
|---|---|---|
| `md_rewriter` (STM32F103, 3,3 V, firmware 1.1) | **Planned** (não está no código). Nota da própria matriz: "5 V chip, byte-wide: check the cart wiring". ID `BF B7`, 4M | `md_rewriter/docs/CART_SUPPORT.md`, seção 1 |
| `oscr_minimal` (`MegaDrive.cpp`, shield `boards/16_bits`) | Os caminhos de gravação que vi tratam `flashid` `0xC2F1` e `0x017E` (chips de 16 bits). **Sem caso para `0xBFB7`.** Há `writeFlash(0x5555/0x2AAA, ...)` com `0xAA`/`0x55` (linhas ~2012 a 2046), não conferi para qual chip. `MdFlash.h` e `MdFlashCore.h` existem, com testes em `pc-tests/test_mdflash.cpp` | `oscr_minimal/firmware/oscr/src/cores/MegaDrive.cpp`; `docs/referencia/limites-md.md` |

Consequência: **os dois gravadores precisam de código novo** para o par de SST39SF040 do MD-2 (entrada de chip e comandos). Isso é tarefa deles (repositórios fora deste, somente leitura aqui); o foxcarts só escreve a nota de requisitos.

## Requisitos que o cartucho MD-2 impõe ao gravador (derivados do spec, a confirmar)

1. Dois chips de 8 bits em paralelo (byte alto em D15 a D8, baixo em D7 a D0). Cada comando (`AAh`, `55h`, `A0h`...) vai **nos dois chips ao mesmo tempo**; o ID (`BFB7`) volta **repetido nas duas metades**.
2. Endereços de comando `5555h`/`2AAAh` **do chip**. Como o chip é ligado a A1 do 68000 como A0 dele, o endereço no barramento do cartucho é o dobro; **PENDENTE** conferir a conversão antes de desenhar a ligação.
3. `/WE` do cartucho: o par recebe escrita por `/LWR` e/ou `/UWR` (**PENDENTE** definir; o `md_rewriter` não liga `/UWR` nem `/CAS2`, achado L2 do `HARDWARE_REVIEW.md`, enquanto o `oscr_minimal` liga os dois: D7 e D3 no `pinmap.md`).
4. Limite de tamanho: 2 MiB por placa (`boardLimit`, `md_rewriter`).
5. Tensão: o `md_rewriter` é 3,3 V; o cartucho é 5 V. O próprio projeto avaliou o risco (achado L3: ok com entradas TTL; PA0 a PA6 não toleram 5 V mas só são saídas).

## Ainda PENDENTE (sem fonte primária)

- Significado elétrico de `/ASEL` (B26), `/CAS0` (B16), `/CE_HI`, `/DTACK` (B20): as docs locais só dão nomes e ligações. O Sega Retro bloqueou a leitura automática.
- Mapa de memória: janela de SRAM e registrador `$A130F1`; SSF2 (`$A130F3` a `$A130FF`) só aparece como "Model (read only)" no `md_rewriter`, nunca rodou em cartucho.
- Tempo de acesso de ROM do 68000 do MD contra flash de 70 ns.
- O mesmo vale para o endereçamento exato de cada gravador em palavras: ler `MdFlash.h` com calma antes de fechar a ligação de A0 a A18.

## Fontes locais

`md_rewriter/docs/CART_SUPPORT.md`, `HARDWARE_REVIEW.md`, `KY_SUPPORT.md`; `oscr_minimal/docs/referencia/limites-md.md`, `megadrive-bancada-md-rewriter.md`, `planos/melhorias-megadrive-hardware.md`; `oscr_minimal/firmware/oscr/src/cores/MegaDrive.cpp`.
