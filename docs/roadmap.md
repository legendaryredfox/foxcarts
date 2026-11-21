# Roteiro de consoles (decisão do usuário, 2026-11-21)

Ordem: **Famicom (feito em rascunho) → NES (em andamento) → Mega Drive → SNES.** O repositório não se limita a esses consoles (ver README); esta é só a ordem atual.

| Alvo | Estado | Notas |
|---|---|---|
| Famicom (60 pinos) | PCB roteada, DRC 0; aguarda revisão do usuário e aprovação da fase 6 | `famicom/` |
| NES (72 pinos) | Esquemático feito (ERC 0), layout em andamento | `nes/`, `nes/docs/` |
| Mega Drive | **Próximo alvo.** Spec e plano em rascunho: `megadrive/docs/spec.md`, `plan.md` (D30). Variantes até 2/4/8/10 MB, com e sem save; gravadores `md_rewriter` e `oscr_minimal` | Referências no `~/development/hardware`: `md_rewriter` (backup/restauração e gravação de ROMs e saves em cartuchos flash de terceiros), `oscr_minimal/docs/planos/melhorias-megadrive*.md`, `oscr_minimal/docs/planos/adaptador-passante-pier-solar.md`, `oscr_minimal/docs/planos/placas-cartuchos-open-source-roms-especiais.md` (lista de projetos abertos de Mega Drive, ex. OpenDrive-Genesis, Open-ED; **não verificados por nós**) |
| SNES | Depois do Mega Drive | Ver abaixo |

## SNES: cartuchos com Super FX e "processador alternativo"

Intenção do usuário: tentar cartuchos da família FX (Star Fox, Yoshi's Island: GSU-1/GSU-2) com **um processador alternativo** no lugar do chip original. Pontos para tratar quando o SNES começar (nada disso foi pesquisado ainda; **não presumir**):

1. **Regra do projeto.** O `CLAUDE.md` seção 1 diz "sem FPGA, CPLD em BGA/QFP, MCU no cartucho ou BGA". Um processador alternativo (MCU, FPGA ou CPLD) **exige exceção explícita** e decisão do usuário sobre qual regra relaxar (THT? sem BGA/QFP? sem montagem industrial?). O NES já abriu uma exceção só para o CIC em MCU (D-N1).
2. **Documentação de referência** a ler antes de qualquer desenho: `oscr_minimal/docs/planos/placas-cartuchos-open-source-roms-especiais.md` (cita Super FX GSU-1/GSU-2, SA-1 e outros chips especiais do SNES; marca que não existe placa aberta de Super FX, só repro com chip doador), `oscr_minimal/docs/referencia/funcoes-oscr.md` (o que o OSCR lê) e as fontes ali citadas (Fabien Sanglard sobre cartuchos SNES, SNESdev GSU). Conferir cada fato nas fontes originais.
3. **Alternativa ao GSU**: o que o "processador alternativo" substitui (só o coprocessador? também a lógica de mapeamento e a RAM?), qual dispositivo (MCU rápido, FPGA, CPLD), e se existe implementação aberta do GSU para reutilizar (**a pesquisar**; licença a conferir).
4. **Gravação**: o `oscr_minimal` só grava flash de NES Maker (mapper 30) e A29040B; para SNES seria preciso código novo (nota em `oscr_minimal/docs/planos/cartuchos-foxcarts.md`).
5. **Mecânica**: conector de cartucho SNES (62 pinos), medidas e carcaça a pesquisar e conferir com cartucho real, como no Famicom/NES.

## Mega Drive: primeiros passos (quando começar)

Seguir o mesmo método do Famicom (CLAUDE.md seção 9): referência (pinagem do conector de 64 pinos em três fontes, ⏸), esquema conceitual (⏸), footprints, esquemático, layout, fabricação, montagem e teste. Reaproveitar o que o `md_rewriter` e o `oscr_minimal` já documentam sobre o barramento e a gravação em flash de Mega Drive.
