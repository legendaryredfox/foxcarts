# foxcarts: cartuchos regraváveis abertos para consoles retrô

Cartuchos regraváveis abertos para consoles retrô, pensados para ser **montado em casa**: componentes THT em soquete, PCB de 2 camadas, sem FPGA, CPLD, MCU ou SMD. O projeto não se limita a um console: a primeira placa é o **Famicom (60 pinos)**, o NES (72 pinos) é o próximo candidato, e outros cartuchos podem entrar depois, conforme o autor decidir.

![PCB foxcarts Famicom v1.0, lado da etiqueta (render 3D)](docs/img/foxcarts-famicom-v1.0-top.png)

![PCB foxcarts Famicom v1.0, lado traseiro (render 3D)](docs/img/foxcarts-famicom-v1.0-bottom.png)

## Roteiro

Famicom → NES → Mega Drive → SNES (neste, a tentativa é de cartuchos Super FX com um processador alternativo). Detalhes em `docs/roadmap.md`.

## Estado (2026-11-20)

- **Layout da PCB Famicom v1.0 concluído em rascunho**: ERC sem erros, DRC sem violações nem ligações abertas, verificação de netlist contra `famicom/docs/pinmap.md` OK.
- **Nada foi fabricado nem testado em hardware.** A pinagem foi cruzada entre fontes (nesdev, OSCR, famicart), mas não medida em cartucho real. Há itens marcados `PENDENTE` em `famicom/docs/pinmap.md` e `docs/decisoes.md`.
- Falta a revisão visual do autor (fase 5) antes de qualquer envio para fabricação. Estado detalhado em `docs/continuacao.md`.

## Arquitetura

- Flash paralela NOR **SST39SF040** (512 KB, DIP-32, em soquete) + CHR-RAM (SRAM DIP) + lógica 74HCT em DIP.
- Mapper alvo da fase 1: **30 (UNROM 512)**, o único com gravação em flash já implementada no OSCR.
- Gravação pelo próprio slot do cartucho, com o cartucho fora do console, usando o gravador do projeto irmão [`oscr_minimal`](https://github.com/legendaryredfox/oscr_minimal) ou um gravador de apoio com Arduino Uno (`docs/referencia/gravador-uno.md`). O cartucho não tem USB nem MCU.
- PCB: 2 camadas, 1,2 mm, HASL sem chumbo, encomendável no pedido mais barato da JLCPCB.

## Estrutura

```
famicom/hardware-v1.0/   projeto KiCad (esquemático, PCB, regras)
famicom/docs/            pinmap (fonte da verdade), contorno, esquema conceitual
_lib/                    símbolos e footprints compartilhados
docs/                    spec, plano, decisões (D1...), referências, imagens
tools/                   check_netlist.py e geradores
nes/                     variante NES (fase posterior)
```

Abra `famicom/hardware-v1.0/foxcart.kicad_pro` no KiCad 9 ou superior.

## Documentação

- `docs/decisoes.md`: log de decisões e desvios, com motivo.
- `docs/plan.md` e `docs/continuacao.md`: fases e como retomar.
- `famicom/docs/pinmap.md`: pinagem do conector de 60 pinos.

## Licenças

- Hardware e documentação: **CC BY-NC-SA 4.0** (`LICENSES/CC-BY-NC-SA-4.0.txt`).
- Software próprio: **PolyForm Noncommercial 1.0.0** (`LICENSES/PolyForm-Noncommercial-1.0.0.md`).
- Uso livre para fins não comerciais. Código e material de terceiros mantêm a licença original.

## Atribuições

- Gravador e firmware de referência: OSCR e o projeto irmão `oscr_minimal`.
- Medidas do cartucho Famicom: [Gumball2415/NES-Famicom-Cartridge-Dimensions](https://github.com/Gumball2415/NES-Famicom-Cartridge-Dimensions) (TAPR OHL v1.0), footprint dos contatos recriado em `_lib/` com atribuição.
- Referência de circuito: [tspoon4/famicart](https://github.com/tspoon4/famicart) (MIT); mapper e pinagem: [nesdev wiki](https://www.nesdev.org/wiki/).
