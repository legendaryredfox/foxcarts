# Conectores e cartuchos: originais e famiclones (pesquisa de 2026-11-21)

Pesquisa feita a pedido do usuário (web, nesdev wiki e fóruns, GitHub, Reddit, fóruns brasileiros). **Resultado: não há medida publicada de conector ou cartucho de famiclone brasileiro.** Nenhuma busca no Reddit ou no GitHub trouxe medida de clone. Não há tolerância de espessura publicada para o conector do console (nem datasheet). Tudo abaixo é dado de fórum ou de matéria, **não confirmado por datasheet**.

Decisão (D29): espessura **1,2 mm mantida**.

## Formatos dos clones brasileiros (matérias, sem medidas)

| Console | Cartucho aceito | Fonte |
|---|---|---|
| Dynavision (Dynacom, 1989) | 60 pinos (com adaptador, 72) | [Wikiwand](https://www.wikiwand.com/es/Famicl%C3%B3n), [Campo Grande News](https://www.campograndenews.com.br/lado-b/games/conheca-mais-sobre-alguns-dos-primeiros-famiclones-brasileiros) |
| Phantom System (Gradiente) | 72 pinos, com adaptador para 60 | [Red Bull](https://www.redbull.com/br-pt/ataque-dos-clones-os-grandes-consoles-brasileiros-paralelos) |
| Top Game / Turbo Game (CCE) | **slot duplo, 60 e 72 pinos** | [Critical Hits](https://criticalhits.com.br/artigos/os-clones-do-nintendinho-no-brasil), [Legião dos Heróis](https://www.legiaodosherois.com.br/lista/10-clones-brasileiros-de-video-games.html) |
| Polystation | 60 pinos | [Overpower Ninja](https://www.op.ninja/jogos/polystation-como-um-clone-do-nintendinho-com-cara-de-playstation-ficou-famoso-no-brasil) |

## Espessura da placa e encaixe (fóruns; polegadas convertidas)

| Fonte | Dado | mm |
|---|---|---|
| nesdev wiki, [NES](https://www.nesdev.org/wiki/NES_cartrige_dimensions) e [Famicom](https://www.nesdev.org/wiki/Famicom_cartridge_dimensions) | placa de original, paquímetro ±0,05 mm | 1,2 |
| kevtris, [nesdev t=2836](https://forums.nesdev.org/viewtopic.php?t=2836), 2006 | conector "para 0,043"". Para 0,062" "funciona, mas folga e balança"; sugere dobrar os pinos para fora | 1,09 / 1,57 |
| kyuusaku, [nesdev t=2162](https://forums.nesdev.org/viewtopic.php?t=2162), 2006, medida própria | placa de jogo Famicom 0,050"; conector "para 0,054"–0,070""; 0,063" "justo" | 1,27 / 1,37–1,78 / 1,60 |
| Memblers, mesma thread | placa NES 0,045" | 1,14 |
| krzysiobal, [KrzysioCart](https://forums.nesdev.org/viewtopic.php?t=15757) | placa de 1 mm "para não abrir os pinos"; testada em MT777DX, IQ502, SP60, RINCO | 1,0 |
| [Famiclone Shelf](http://thefamicloneshelf.blogspot.com/) | placa do Game Genie, mais grossa, entra à força no adaptador; Super Joy IV com porta "muito justa"; clone de SNES com placa fina demais, contato ruim | sem número |
| Usuário, 2026-11-21 | repros que ele tem (cópias): paquímetro | ≈1,5 |

Limitações: a thread do kyuusaku se contradiz (original 1,27 mm abaixo da faixa que ele dá para o conector, 1,37 mm); o conector não tem fabricante nem código; os números de 2006 não têm datasheet. A afirmação de 0,050" que aparecera numa busca está nessa thread (t=2162), não na de bordas chanfradas.

## Passo (pitch) dos contatos

- NES 72 pinos: **2,50 mm** (nesdev, "Cartridge connector"; teaguecl em [t=619](https://forums.nesdev.org/viewtopic.php?t=619): conectores de reposição de 2,54 mm acumulam desvio e dão curto entre pinos).
- Famicom 60 pinos: 2,54 mm.
- No [famicomworld](https://www.famicomworld.com/forum/index.php?topic=13759.0), um conector de borda de 2,54 mm com cartucho NES de 2,50 mm: os pinos das pontas ficam deslocados mas conectam, e só dá curto se forçar (relato de um usuário, 2017).
- Risco para a placa NES: um clone com slot de 72 pinos a 2,54 mm. **Não há dado do Turbo Game.**

## Pendências (usuário)

- No Turbo Game (slot de 72 pinos): medir com paquímetro a distância entre os contatos extremos de uma mesma fileira (pinos 1 e 36, 35 passos) e dividir por 35: 2,50 ou 2,54 mm.
- Medir a repro nos fingers e no centro da placa.
- Se o encaixe de 1,2 mm for frouxo ou der contato ruim no Turbo Game, reabrir a espessura (D29) com a medida do slot.
