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


## Terceira fonte do dedo (2026-11-22)

`GENESIS-EDGE.kicad_mod` em `soniccd123/Genesis-FeRAM-Cart` e `soniccd123/OpenDrive-Genesis` (créditos a db-electronics; **sem LICENSE**, só a medida foi usada): 64 pads SMD **1,905 × 6,858 mm**, passo 2,54 mm, A em B.Cu (A1 à esquerda), B em F.Cu, máscara aberta nas duas faces, sem pasta. Três valores agora: 2,0 × 6,5 (Open-ED), 1,52 × 6,0 (MD-Flash-Cart-4MB), 1,905 × 6,858. Footprint provisório do projeto: **1,9 × 6,5 mm** (D35). Continua PENDENTE medir um cartucho real.


## Medida do usuário (2026-11-23)

O usuário mediu o cartucho: **83 mm (largura) × 49 mm (altura, dedos incluídos) × 2 mm**. Disse que a PCB pode **crescer 15 mm para cima**: altura máxima **64 mm**, dedos incluídos. Sobre o 2 mm, o usuário confirmou **manter a espessura em 1,6 mm** (D31; padrão da JLCPCB e das três fontes abertas). Contorno do projeto: **83,0 × 64,0 mm** (antes 83,5 × 66,0, do Open-ED). A divergência de altura (66 ou 60 mm) fica resolvida por esta medida; o dedo exato continua PENDENTE (D35).

## Dedos e furos de fixação (usuário, 2026-11-23)

- **(substituído pelo D43: dedo 1,905 × 6,858 mm, dado online)** Comprimento do dedo: 12,5 mm (o usuário escreveu "1,25 cm"; interpretado como comprimento). Largura continua 1,9 mm (provisória, D35). As fontes abertas davam 6,0 a 6,9 mm: a medida do usuário vence.
- **Dois furos de fixação** a **33 mm de altura** (contados da borda dos dedos, premissa minha) e a **7 mm da borda lateral**: centros em 7 mm e 76 mm de x, distância entre furos 69 mm (o smdCart cita ≈ 70 mm). **Diâmetro PENDENTE:** uso 6,75 mm (valor do smdCart, não medido). Furo não galvanizado.

### Furos: diâmetro e distância (2026-11-23, preferência do usuário por dados online)

O usuário mediu o furo em **6 mm**, mas pediu para **preferir os dados online** nas furações. Usado o do smdCart (README, único dado online achado): **Ø 6,75 mm** (+≈ 1 mm se galvanizado; aqui não galvanizado) e **70 mm entre os furos**, o que põe os centros a **6,5 mm** da borda lateral (o usuário disse 7 mm; diferença de 0,5 mm). A altura **33 mm** vem só do usuário (sem dado online). Centros: x = 106,5 e 176,5, y = 81,0 (placa em X0=100, Y1=114). Não achei outra fonte; o padrão de furos muda entre carcaças (Genesis, 32X, EA). Para voltar ao valor medido: `HOLE_D`/`HOLE_DX` em `tools/layout_md.py`.

## Dedo do conector: pesquisa em repositórios (2026-11-23, D43)

O usuário pediu para pesquisar os dedos na internet (GitHub, GitLab, buscadores) e usar os dados. Clonei 19 repositórios do GitHub e li os `.kicad_pcb` e `.kicad_mod` (pads retangulares de 64 contatos). Buscas no GitLab (API) e em buscadores não acharam projeto de cartucho Mega Drive com medida de dedo; o único GitLab ligado ao assunto é o do MegaWiFi (só firmware). Resultados (largura × comprimento do pad):

| Largura × comprimento (mm) | Onde |
|---|---|
| **1,905 × 6,858** (0,075 × 0,27 pol) | `GENESIS-EDGE` (db-electronics) em Bobrowicz/Sega-Genesis-Flash-Cart, soniccd123/OpenDrive-Genesis, soniccd123/Genesis-FeRAM-Cart; mesmo valor em windsorschmidt/md-flashcart |
| 1,778 × 6,096 (0,07 × 0,24 pol) | ponchick/MD-Cart-1x16bit (e -SRAM) e viuhimciuc/Cartridge-SEGA (placas GEN-CART-171, cópias de placas originais) |
| 1,78 × 6,985 | jkfritcher/ps1_md_cart |
| 1,6764 × 6,4516 | X-death25/X-Flash |
| 1,524 × 6,0 | tehKaiN/smdCart, MiGeRA/MD-Flash-Cart-4MB |
| 1,524 × 5,08 | MouseBiteLabs/Genesis-Cartridges (59 pads) |
| 2,0 × 6,5 | Krikzz Open-ED |

Faixa: largura 1,524 a 2,0 mm; comprimento 5,08 a 6,985 mm. **Nenhuma fonte chega perto de 12,5 mm** (o usuário mediu 12,5 mm no cartucho; ele pediu para usar os dados online). **Escolha: 1,905 × 6,858 mm** (valor mais repetido, dentro da faixa; comprimento maior dá mais margem ao contato do soquete sem tocar nos vizinhos, folga entre dedos 0,635 mm). Sem máscara sobre os dedos. Chanfro: 30° (PCBWay Advanced Flash) ou 45° (Tindie vgcables): a decidir no pedido. Fontes sem arquivo LICENSE ou com licenças diferentes: só a medida foi usada.
