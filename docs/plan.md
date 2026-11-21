# Plano — foxcarts v1.0 (Famicom, mapper 30)

Base: `CLAUDE.md` (fases e pontos de parada ⏸) e `docs/spec.md`. Marque o que já foi feito.

## Já feito (2026-11-18)

- [x] `CLAUDE.md`, decisões iniciais, nota no `oscr_minimal` (`docs/planos/cartuchos-foxcarts.md`).
- [x] Pesquisa de medidas do cartucho Famicom (largura 90 mm, contatos 78,4 mm, 30 fingers/face a 2,54 mm, PCB 1,2 mm).
- [x] `docs/spec.md`.

## Fase 0 — Preparação (0,5 dia)

- [ ] `git init`; `.gitignore`; mover `open-nes-famicom-flashcart.md` para `docs/historico/` (se o usuário aprovar).
- [ ] Criar `docs/decisoes.md` (D1: descartar FPGA; D2: mapper 30; D3: 1,2 mm; D4: HASL; D5: licença; D6: soquete) e `docs/continuacao.md`.
- [ ] Clonar em `vendor/`: `NES-Famicom-Cartridge-Dimensions`, `famicart`, `FC-AOROM-UNROM` (só leitura).
- [ ] Decidir a licença final (CC BY-NC-SA 4.0 e software).

## Fase 1 — Referência ⏸ (1–2 dias)

- [ ] Ler `NES.cpp` (OSCR): `NESmaker_*`, `writeFlash`, IDs. Anotar endereços, bancos, tempos.
- [ ] Confirmar no nesdev: registrador do mapper 30, variante autogravável, 74*139, mapeamento dos endereços do SST39SF040 (`$5555`/`$2AAA`) e como o banco 0/1 faz a tradução.
- [ ] Extrair a pinagem Famicom de 3 fontes (`oscr_minimal/boards/famicom/docs/pinmap.md`, nesdev, projetos de referência) e gerar `famicom/docs/pinmap.md`.
- [ ] Escrever `docs/referencia/mapper30.md` e `flash-sst39sf040.md`.
- **Saída:** contrato com o gravador fechado, pinmap aprovado pelo usuário.

## Fase 2 — Esquemático conceitual ⏸ (1–2 dias)

- [ ] Diagrama de blocos: conector, 74*139 (decodificação), latch do registrador (74HC273/377 ou equivalente THT), flash SST39SF040, SRAM 62256, jumpers de espelhamento.
- [ ] Escolher CIs THT **prontamente disponíveis** (disponibilidade vence preço; DigiKey/Mouser/LCSC/AliExpress, mais de um fornecedor e uma alternativa por linha). Rascunho de BOM com custo.
- [ ] Avaliar footprints DNP para mappers 0/2/3/7 sem aumentar área ou custo (F8).
- [ ] Checar tempos de acesso contra o ciclo do 6502/PPU.
- **Saída:** esquema em blocos e BOM com custo aprovados.

## Fase 3 — Footprints ⏸ (1 dia)

- [ ] Criar em `_lib/` o footprint dos edge fingers (60 pads, medidas do repositório de referência, atribuição TAPR OHL).
- [ ] Footprints: DIP-32 (soquete), DIP-28, DIP-14/16/20, capacitores, jumpers.
- [ ] Contorno da PCB: 90 mm largura, aba de 78,4 × 10,7 mm; furos/recortes conforme referência (mantidos, D19).
- **Saída:** `_lib/` revisado.

## Fase 4 — Esquemático (KiCad) (2–3 dias)

- [ ] `famicom/hardware-v1.0/foxcart.kicad_sch` pelo MCP (verificar `list_tool_categories`).
- [ ] ERC sem erros; `tools/check_netlist.py` contra `pinmap.md`.

## Fase 5 — Posicionamento e roteamento ⏸ (2–3 dias)

- [ ] Contorno, componentes, alturas (soquete vs. carcaça), roteamento (Freerouting via MCP), plano de terra com vias de costura sem cobrir fingers.
- [ ] DRC sem erros; render 3D; revisão visual com o usuário.

## Fase 6 — Fabricação ⏸ (1 dia)

- [x] (gerado 2026-11-21, não enviado) Gerbers, drill, BOM, zip em `famicom/fab/`; `PEDIDO.md` (1,2 mm, HASL sem chumbo, chanfro nos fingers).
- [ ] Visualizador independente; conferir o contorno.
- [ ] Encomendar na JLCPCB **só com aprovação do usuário**.

## Fase 7 — Montagem e teste (1 dia + espera da placa)

- [ ] `docs/montagem.md` (ordem de solda: resistores/capacitores, soquetes, jumpers, CIs por último) e `docs/teste.md`.
- [ ] Testes sem energia (continuidade, curto 5 V–GND), depois com energia.

## Fase 8 — Primeira gravação (1 dia, após ter a placa do `oscr_minimal/boards/famicom`)

- [ ] Gravar a flash pelo `oscr_minimal` (após o usuário encomendar `boards/famicom`), seguindo o roteiro de bancada do lado dele.
- [ ] `DETECT` → ID `0xBFB7`, `WRITE_ROM` com ROM de teste, `DUMP_ROM`, CRC32.
- [ ] Rodar no Famicom (ou no NES por adaptador). Logs em `docs/historico/`.

## Depois do NES: Mega Drive e SNES (roteiro em `docs/roadmap.md`, D26)

- [ ] Mega Drive (próximo alvo), depois SNES (tentativa de Super FX com processador alternativo; exige exceção à regra de MCU/FPGA).

## Famicom e NES v1.1: flash em PLCC-32 (D33, decisão de 2026-11-21)

- [ ] `_lib`: footprint `PLCC-32_THT-Socket` feito (2026-11-21); falta o símbolo/ligação de footprint (os números dos pinos são os mesmos do DIP-32).
- [x] Famicom v1.1 (2026-11-21): flash em PLCC-32 THT, relayout pelo Freerouting (`BOARD=famicom`, `tools/build_board.sh famicom`), DRC 0, 0 ligações abertas, paridade 0, ERC 0, `check_netlist` OK; gerbers, BOM, renders e docs em v1.1. **Não enviado à JLCPCB.** Mudanças em relação à v1.0: U1 em PLCC-32; layout refeito (a v1.0 está no commit `d16737f`).
- [x] NES v1.1 (2026-11-21): idem; DRC 0, 0 ligações abertas, paridade 0, ERC 0, `check_netlist --board nes` OK; gerbers, BOM, renders em v1.1. **Não enviado.** O `ImportSpecctraSES` do MCP passou a falhar no NES; `tools/ses_import.py` importa o `.ses` direto (usar quando o MCP falhar).
- [ ] Escolher e conferir o soquete (altura na carcaça, disponibilidade) e o extrator de PLCC.

## Fase 9 — NES (v2) e mappers extras

- [x] (2026-11-21) `nes/docs/pinmap.md` (rascunho, 3 fontes, aguarda aprovação ⏸) e clones em `vendor/`. D-N1 decidido; footprint, esquemático e layout do NES feitos (2026-11-21, ERC 0, DRC 0); gerbers e BOM gerados, não enviados. Falta: aprovação do pinmap/CIC, medir cartucho NES real, revisão do usuário.
- [ ] `nes/` com o mesmo fluxo (72 pinos, PCB maior; medidas a pesquisar em `NES-EWROM-01` do repositório de referência).
- [ ] Mappers extras (0/2/3/7): o que o `oscr_minimal` não grava vira tarefa de código no repositório dele.

## Dependências e caminho crítico

Fase 1 → 2 → 3 → 4 → 5 → 6 → encomenda → 7 → 8. A placa do `oscr_minimal/boards/famicom` (ainda não encomendada) é o gravador do projeto e bloqueia a fase 8 até ser encomendada e montada.

## Respostas do usuário (2026-11-18)

1. `git init` e mover o `.md` de pesquisa: feito.
2. Sem TL866/T48. Só tem o que está no `oscr_minimal` (Arduino Uno, fonte 13 V, PICkit 2 clone). Plano: gravador com Uno + 2× 74HC595 + TommyPROM (`docs/referencia/gravador-uno.md`), tarefa nova **G0** abaixo.
3. Tem Famicom.
4. Licença: livre para uso não comercial (CC BY-NC-SA 4.0 hardware, PolyForm Noncommercial software).

## Tarefa paralela G0 — Gravador Uno: **PRIORIDADE BAIXA** (2026-11-21: o gravador principal é o `oscr_minimal`; o usuário quer o gravador Uno também, mas despriorizado; fazer quando não houver nada mais importante)

- [x] (2026-11-21) Baixar o TommyPROM em `vendor/` (só leitura); ler hardware e driver SST39SF.
- [ ] Conferir datasheet oficial (5 V, tempos, comandos, pinout DIP-32). Licença do TommyPROM: **não encontrada** (D21).
- [ ] (a) guia de protoboard escrito em rascunho (`tools/gravador_uno/README.md`); (b) shield KiCad ainda não feito. Entregar **as duas formas** (decisão do usuário, 2026-11-18), em `tools/gravador_uno/`: (a) guia de protoboard e de placa perfurada, com mapa de ligações para leigos (modelo: `oscr_minimal/tools/pic/shield_uno/`); (b) shield de Arduino Uno em KiCad, THT, 2 camadas, com soquete DIP-32. Ambos usam a mesma pinagem do TommyPROM.
- [ ] Gravar uma ROM de teste e reler; medir o tempo.
- Não bloqueia as fases 1–7, mas bloqueia a Fase 8 se a placa do `oscr_minimal` não tiver sido encomendada.

## Perguntas em aberto

1. Quer o gravador Uno como shield KiCad (`tools/gravador_uno/`) ou só protoboard/perfurada?
2. Pode gerar a fase 0 (`decisoes.md`, `continuacao.md`, licenças) agora?
