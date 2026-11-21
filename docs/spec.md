# Especificação — foxcarts v1.0 (Famicom, mapper 30)

Derivada do `CLAUDE.md` (que prevalece em caso de conflito). Estado: rascunho de 2026-11-18, nada validado em hardware.

## 1. Objetivo

Cartucho **Famicom regravável**, montável em casa com ferro de solda, de custo mínimo, que roda jogos homebrew/ROMs em mapper 30 (UNROM 512 autogravável). A regravação é feita **fora do console**, pelo gravador `oscr_minimal` (placa `boards/famicom`), ou, enquanto essa placa não existe, retirando a flash do soquete e usando TL866/T48.

## 2. Escopo

**Dentro (v1.0):** PCB do cartucho Famicom, 2 camadas, 1,2 mm; flash SST39SF040 em soquete DIP-32; CHR-RAM 32 KB (SRAM DIP-28); lógica 74HC em DIP; documentação de montagem e teste; BOM com custo.

**Fora (v1.0):** NES de 72 pinos (v2); FPGA/CPLD; MCU ou USB no cartucho; saves com bateria; áudio de expansão; carcaça impressa; mappers com gravação inexistente no OSCR (só preparar jumpers/footprints DNP, custo zero).

## 3. Requisitos funcionais

| ID | Requisito | Verificação |
|---|---|---|
| F1 | Encaixa e faz contato no slot do Famicom e no slot Famicom do `oscr_minimal` | Medidas conforme `CLAUDE.md` seção 6; teste de continuidade; inserção real |
| F2 | PRG: 512 KB em 32 bancos de 16 KB; banco selecionado por registrador em `$8000–$FFFF`; último banco fixo em `$C000` | Teste de leitura de bancos via OSCR |
| F3 | CHR: RAM de 32 KB com 4 bancos de 8 KB (bits 6–5 do registrador) | ROM de teste que escreve/lê CHR-RAM |
| F4 | Espelhamento one-screen pelo bit 7; jumper de solda para H/V fixo | ROM de teste |
| F5 | Escrita pela CPU em `$8000–$BFFF` chega ao `/WE` da flash; sem bus conflict (variante autogravável) | `WRITE_ROM` do OSCR, ID `0xBFB7` |
| F6 | Flash reconhecida por ID `0xBFB7` em `$8000/$8001` com comando de ID | `DETECT` ("NESmaker Flash Found") |
| F7 | Flash em soquete DIP-32 (troca e gravação externa) | Inspeção |
| F8 | Footprints/jumpers DNP para os mappers 0, 2, 3, 7 sem chip extra e sem crescer a PCB | Revisão de BOM e área |

*(Pontos F2–F6 vêm do `NES.cpp` do OSCR e do nesdev UNROM512; a fase 1 confirma cada um. O registrador `M CC PPPPP` ainda não foi confirmado no nesdev.)*

## 4. Requisitos não funcionais

- **Custo:** BOM THT barata; placa no pedido básico da JLCPCB (lote de 5, HASL sem chumbo). Meta numérica de custo por cartucho: a definir após a BOM da fase 2.
- **Montável em casa:** só THT; sem peça com passo menor que 2,54 mm; soquetes onde ajudar o reparo.
- **Tempos:** flash e SRAM de 70 ns ou melhor; lógica 74HC/74HCT que atenda ao 6502/PPU do Famicom (conferir na fase 2).
- **Licença:** livre, não comercial (CC BY-NC-SA 4.0 sugerida para hardware; software a decidir). Respeitar licenças dos projetos de referência (TAPR OHL do repositório de medidas, MIT do famicart, CERN-OHL-P do FC-AOROM-UNROM).
- **Idioma:** documentação e silkscreen em pt-BR.

## 5. Interfaces

- **Conector do cartucho:** 60 contatos, 30 por face, passo 2,54 mm, fingers 1,6 × 5,7 mm. Pinagem em `famicom/docs/pinmap.md` (fase 1; fonte da verdade).
- **Gravador:** cartucho no slot Famicom do `oscr_minimal`; comandos `DETECT`, `WRITE_ROM`, `DUMP_ROM` (protocolo `oscr_minimal/docs/referencia/protocolo.md` seção 9).

## 6. Critérios de aceite da v1.0

1. ERC e DRC sem erros; `check_netlist.py` sem divergências.
2. Gerbers revisados em visualizador independente; PEDIDO.md com espessura 1,2 mm, HASL, chanfro.
3. Placa montada: continuidade 5 V–GND ok, 5 V nos CIs com cartucho no console ou no gravador.
4. ID `0xBFB7` lido pelo OSCR (ou programador externo lê o ID da flash).
5. ROM de teste gravada, relida com CRC32 igual, e executada no Famicom.

## 7. Riscos e premissas

| Risco | Mitigação |
|---|---|
| Gravador do OSCR nunca rodou em hardware (D77) | Seguir o roteiro de bancada do `oscr_minimal` (`teste-de-bancada.md`); isolar falhas gravador vs. PCB |
| Registrador do mapper 30 não confirmado no nesdev | Fase 1 fecha antes do esquemático |
| Contatos de HASL desgastam | Aceito; ENIG opcional |
| Espessura 1,2 mm vem de fontes de terceiros | Confirmar com um cartucho real, se houver |
| Altura do soquete DIP-32 vs. carcaça | Verificar na fase 5; alternativa: soquete baixo |
| Cobrir mais mappers sem custo pode não caber | Só jumpers/DNP; se crescer a PCB, fica para v1.1 |
