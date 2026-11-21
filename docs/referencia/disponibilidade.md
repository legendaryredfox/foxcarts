# Disponibilidade de componentes (pesquisa de 2026-11-21)

Pedido do usuário: confirmar a disponibilidade e, se possível, olhar AliExpress e similares. **Limite da pesquisa:** a busca web usada aqui não indexa AliExpress, Mercado Livre nem LCSC de forma confiável; só apareceram distribuidores (Digi-Key, Mouser, Future, RS, Farnell), um anúncio do eBay e LCSC em alguns casos. **Preços em reais e disponibilidade no Brasil: PENDENTE** (o usuário confere nesses sites). Estoques e preços são snapshots de resultados de busca, que se contradizem entre regiões e datas; **conferir na página do distribuidor antes de comprar**.

## Alerta: SST39SF040 em DIP-32 está em fim de vida

É a flash do Famicom, do NES e do MD-2.

| Fonte | Dado |
|---|---|
| [Future Electronics](https://www.futureelectronics.com/p/semiconductors--memory--flash--norflash--nor/sst39sf040-70-4c-phe-microchip-3764149) | aviso de última compra: reservas até **2026-07-01**, últimos embarques até **2027-01-01** (o aviso fala em trocar o pacote WHE por TU) |
| [Mouser UK](https://www.mouser.co.uk/ProductDetail/804-39SF0407CPHE) | marcada como fim de vida, "será descontinuada"; os snapshots divergem (6.104 em estoque a £2,91 em um, estoque 0 e 7.778 em pedido em outro) |
| [Digi-Key US](https://www.digikey.com/en/products/detail/microchip-technology/SST39SF040-70-4C-PHE/2297835) | cerca de **1.841** em estoque a **US$ 3,87** (um snapshot); Canadá e Nova Zelândia aparecem esgotadas; o substituto recomendado é a versão **PLCC-32** (`-NHE`) |
| [eBay](https://www.ebay.com/itm/284423573003) | vendedor na China, DIP-32 nova, **US$ 3,10 + US$ 6,99 de frete**, mais de 10 disponíveis, 12 vendidas (checar a reputação) |
| [RS AU](https://au.rs-online.com/web/p/flash-memory/0352119) | cerca de AU$ 6,00 sem imposto, 140 em estoque |

Consequências para o projeto:

- O DIP-32 só existe em estoque residual; as variantes DIP e PLCC-32 têm o mesmo chip. O PLCC-32 tem soquete de **furo passante** (THT), então a placa pode usar soquete PLCC no lugar do DIP-32 (precisa de footprint e de altura/área diferentes; **não avaliado**).
- Alternativas 5 V, byte-wide, DIP-32, citadas em tabelas de equivalência (**estoque não confirmado**): Macronix `MX29F040CPC-70G`, Numonyx `M29F040B70P3T`, AMD `AM29F040-70PI`. **Comandos e apagamento são diferentes** (setor de 64 KB, endereços de desbloqueio `555h`/`2AAh` e não `5555h`/`2AAAh`), então o código do `oscr_minimal` (NESmaker) e do `md_rewriter` precisaria de uma entrada de chip. **Não trocar o chip sem decisão do usuário.**
- Decisão pendente do usuário: comprar um estoque de SST39SF040 DIP agora, ou trocar de chip/pacote. Ver D32.

## Mega Drive: demais componentes

| Peça | Resultado |
|---|---|
| **FM1808B-SG** (FRAM, SOIC-28) | Digi-Key UK £7,78, Future US$ 7,85 (27 un.), RS £10,22, LCSC US$ 12,78 (16 em estoque), Farnell € 9,92 ([Digi-Key](https://www.digikey.co.uk/en/products/detail/infineon-technologies/FM1808B-SG/4090351), [LCSC](https://lcsc.com/product-detail/FRAM_Infineon-Cypress-Semicon-FM1808B-SG_C2953762.html), [Farnell](https://pt.farnell.com/infineon/fm1808b-sg/non-vol-memory-256kbit-soic-28/dp/2772906)); prazos de 10 a 98 semanas em alguns distribuidores |
| **SRAM 62256 SOP-28** (save) | `CY62256NLL-55SNXI` no [Mouser UK](https://www.mouser.co.uk/ProductDetail/913-CY62256NLL55SNXI) £3,20 a £4,02; `AS62V256A-70SINTR` no LCSC US$ 4,41 (1 un.) a 1,76 (200 un.); `AS6C62256-55SCN` no LCSC (C1351133, preço não lido). Cuidado: algumas variantes são TSOP/STSOP e **não** SOP-28 |
| Flash de 4 MB em **SOP-44** (`29LV320`, MD-4) | **Não achei** em SOP-44; só TSOP-48 (`MX29LV320EBTI-70G` no RS e no LCSC). A peça do MD-Flash-Cart-4MB não foi confirmada à venda. **MD-4 PENDENTE** |
| **AM29F800B** (5 V, 1 MB, SO44) | Datasheet existe; sinais de fim de vida; Farnell lista o TSOP-48 (`AM29F800BB-55EF`), não achei SO44 |
| Flash 64 Mbit (MD-8) | só variantes próximas apareceram (`MX29LV640`, `M29W640`); sem preço da peça exata |
| Soquete DIP-32 torneado (THT) | existem modelos de 32 pinos (Preci-Dip, Mill-Max); sem preço de varejo brasileiro; o termo "soquete" no Mercado Livre devolve chave de soquete (usar "base DIP 32 pinos torneada") |
| 74HC139, CR2032 e porta-pilha | **Não pesquisados** (peças comuns; conferir no momento da BOM) |

## O que ficou pendente

- Preço e estoque em AliExpress, Mercado Livre, LCSC e fornecedores brasileiros (o usuário confere, ou me passa os links).
- Decisão sobre a SST39SF040 (D32).
- Peça de 4 MB em SOP-44 para o MD-4.
