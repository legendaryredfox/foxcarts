# Medidas do cartucho Mega Drive: fontes abertas (2026-11-21)

Pedido do usuário: pegar tudo da internet e dos repositórios locais. **Nenhuma medida foi tirada de um cartucho original por nós**; tudo vem de projetos abertos (que usam placas fabricadas e testadas) e de um README. Conferir com um cartucho real é opcional e continua possível (D31).

## Espessura da PCB: **1,6 mm**

| Fonte | Dado |
|---|---|
| Open-ED (Krikzz, MIT), `pcb_src/open-ed-Rev.B.kicad_pcb` | `thickness 1.6`, pilha de 2 camadas |
| MD-Flash-Cart-4MB (MiGeRA, CERN OHL v1.2), `smd_cart_4m_29lv320.kicad_pcb` | `thickness 1.6` |
| [smdCart](https://www.github.com/tehKaiN/smdCart) (tehKaiN, MPL-2.0), README | "MegaDrive carts have thickness of 1.6mm." |
| Resultado de busca (thread da AtariAge "Genesis homebrew PCBs too thick") | relata um jogo de Genesis original medindo cerca de 0,063" (1,6 mm). **Não li a thread** (403); não confirmado |

**Não herdar o 1,2 mm do Nintendo** (D28/D29). O Mega Drive usa 1,6 mm, que também é a espessura padrão e mais barata da JLCPCB.

## Conector (dedos)

| Dado | Open-ED | MD-Flash-Cart-4MB |
|---|---|---|
| Dedos | 32 por face (64), A1–A32 em uma face, B1–B32 na outra | 64 pads (`B01`–`B32`, `A01`–`A32`) |
| Passo | **2,54 mm** | 2,54 mm |
| Largura × comprimento do dedo | 2,0 × 6,5 mm | 1,52 × 6,0 mm |
| Posição | A*n* e B*n* na mesma coordenada x, uma em cada face; pino 1 de A oposto ao 32 de B | idem |

As duas fontes divergem nas dimensões do dedo (2,0 × 6,5 contra 1,52 × 6,0 mm). **Plano:** footprint com 1,8 × 6,5 mm? **Não decidir ainda**: medir um cartucho real ou comparar com um terceiro projeto antes da fase M3. Máscara de solda: nenhuma sobre os dedos (smdCart).

## Contorno

| Dado | Fonte |
|---|---|
| Largura **≈ 83,5 mm** (x de 101,4 a 184,9 mm) × altura 66,0 mm (y de 48,5 a 114,5 mm), cantos de inserção arredondados (raio ≈ 2 mm), entalhe pequeno no lado oposto | Open-ED `Edge.Cuts` |
| Caixa de 83,95 × 49,15 mm | MD-Flash-Cart-4MB (placa só de ROM, menor) |
| Altura máxima do cartucho ≈ 60 mm "senão não cabe na carcaça" | smdCart README |
| Furos mecânicos a 70 mm de distância, Ø ≈ 6,75 mm (+1 mm para a galvanização) | smdCart README |

Divergência: Open-ED tem 66 mm de altura, o smdCart diz que o máximo é cerca de 60 mm (provavelmente medidas diferentes, uma inclui o dedo). **PENDENTE:** medir a carcaça ou um cartucho real antes do layout. O usuário autorizou crescer além do corpo original se couber na carcaça (Q-MD5, D31).

## Licenças

Open-ED: MIT. MD-Flash-Cart-4MB: CERN OHL v1.2. smdCart: MPL-2.0. MouseBiteLabs/Genesis-Cartridges: CC-BY-SA-4.0 (README sem medidas). **Só fatos e medidas foram usados**; o footprint e a placa são redesenhados (regra do projeto, CLAUDE.md seção 8). O MD-Flash-Cart-4MB e o smdCart não servem de base de layout sem rever a licença.
