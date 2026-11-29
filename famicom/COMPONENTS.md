# Componentes a comprar, foxcarts Famicom v1.1

Gerado de `docs/bom.md` e `fab/bom-v1.1.csv` (2026-11-21). Preço e estoque: **pesquisa de 2026-11-28 na seção "Onde comprar"** abaixo (resultados de busca, não cotação; conferir na página antes de comprar). Flash em PLCC-32 com soquete de furo passante (D33).

## Circuitos integrados

| Ref | Peça | Pacote | Por cartucho | Lote de 5 | Observação |
|---|---|---|---|---|---|
| U1 | **SST39SF040-70-4C-NHE** (flash 512 KB, 5 V) | PLCC-32 | 1 | 5 | O DIP-32 está em fim de vida (D32). ID `0xBFB7`. AT29C040A **não** serve (comandos diferentes) |
| U2 | **62256** SRAM 32 KB (CHR-RAM), ex. AS6C62256-55PCN | DIP-28 de 600 mil | 1 | 5 | Alternativas: CY62256, HM62256 |
| U3 | **74HCT273** | DIP-20 | 1 | 5 | Alternativa: 74HCT377 (conferir pinagem e clock). 74HC273 puro não, sem conferir os níveis |
| U4 | **74HCT139** | DIP-16 | 1 | 5 | 74HC139 só conferindo os níveis de entrada |
| U5, U6 | **74HCT32** | DIP-14 | 2 | 10 | 74HC32 só conferindo os níveis |

Compre 74**HCT**, não 74HC. Leve 1 ou 2 unidades a mais de cada, principalmente da flash.

## Soquetes

| Para | Soquete | Por cartucho | Lote de 5 |
|---|---|---|---|
| U1 | **PLCC-32 de furo passante** (Mill-Max 940-44-032-24-000000, Assmann A-CCS-032-Z-T ou Winslow WPLCC032-T3RC) | 1 | 5 |
| U2 | DIP-28 de 600 mil | 1 | 5 |
| U3 | DIP-20 | 1 | 5 |
| U4 | DIP-16 | 1 | 5 |
| U5, U6 | DIP-14 | 2 | 10 |

Para tirar o chip do soquete PLCC: **extrator de PLCC**. Altura do soquete contra a carcaça: **PENDENTE**.

## Passivos e sem peça

| Ref | Peça | Por cartucho | Lote de 5 |
|---|---|---|---|
| C1–C6 | Capacitor cerâmico de 100 nF, 5 V ou mais, passo 5,00 mm | 6 | 30 |
| JP1, JP2 | Jumpers de solda (pads na PCB) | 0 | 0 |
| J1 | Fingers de borda de 60 pinos (na PCB) | 0 | 0 |

## Compra no AliExpress (decisão do usuário, 2026-11-28, D48)

O usuário vai comprar **todos os componentes no AliExpress**; só a PCB vai para a JLCPCB. A tabela "Onde comprar" abaixo fica como referência de preço e de plano B.

Termos de busca e o que conferir no anúncio:

| Peça | Buscar | Conferir |
|---|---|---|
| U1 | `SST39SF040-70-4C-NHE PLCC32` | Pacote **PLCC-32** (não DIP, não TSOP). Origem não garantida: o teste é o ID `0xBFB7` lido pelo gravador (`teste.md`); como fica em soquete, chip ruim se troca. Comprar 2 ou 3 a mais |
| U2 | `62256 DIP28` (ex. `AS6C62256-55PCN`, `HM62256`, `UM61256`) | **DIP-28 de 600 mil**, 70 ns ou menos (`-55`, `-70`). Usado/retirado de placa serve; comprar 1 a mais |
| U3 | `74HCT273N DIP20` | **HCT**, não HC. DIP-20 |
| U4 | `74HCT139N DIP16` | **HCT**, não HC. DIP-16 |
| U5, U6 | `74HCT32N DIP14` | **HCT**, não HC. DIP-14 |
| Soquete U1 | `PLCC32 socket DIP` / `PLCC32 through hole` | **Furo passante** (pinos para baixo em grade, não "SMD"). Medir o pino: o furo da placa é 0,8 mm (D36) |
| Soquetes U2–U6 | `IC socket DIP round hole` (torneado) | 28 pinos **largo/600 mil (wide)**; 20, 16, 14 estreitos (300 mil) |
| C1–C6 | `100nF ceramic capacitor 104 5mm` | Passo de **5,00 mm**, 50 V ou mais |
| Extrator | `PLCC extractor` | Opcional, para tirar a flash do soquete |

Lotes do AliExpress costumam vir em 5 ou 10 peças; para 5 cartuchos, 10 de 74HCT32 e 6+ das demais.

## Onde comprar (pesquisa de 2026-11-28)

Snapshots de resultados de busca e de páginas de loja; preço e estoque mudam. Digi-Key e Mouser cobram frete e imposto de importação à parte (não calculados). Regra do projeto: disponibilidade vence preço; duas fontes por linha.

| Peça | Fonte 1 | Fonte 2 | Observação |
|---|---|---|---|
| SST39SF040-70-4C-NHE (PLCC-32) | [Digi-Key BR](https://www.digikey.com.br/pt/products/detail/microchip-technology/SST39SF040-70-4C-NHE/2297834): US$ 2,68, 181 em estoque | [Mouser](https://www.mouser.com/en/ProductDetail/Microchip-Technology/SST39SF040-70-4C-NHE?qs=jOBA%2F0BJdSd9%2Bm0KClxKuw%3D%3D): US$ 2,68 (1 un.) a 2,47, 254 em estoque e 1.380 previstos para 2027-01-05 | [Future](https://www.futureelectronics.com/p/semiconductors--memory--flash--norflash--nor/sst39sf040-70-4c-nhe-microchip-6467633): 3.360, US$ 3,12 (10 un.). AliExpress tem lotes baratos de origem não confirmada (risco de chip remarcado). Não achei no Mercado Livre |
| AS6C62256-55PCN (SRAM DIP-28) | [Newark](https://www.newark.com/alliance-memory-inc/as6c62256-55pcn/sram-256kbit-0-to-70deg-c-dip/dp/82AK3846): US$ 8,22 (1 un.), 71 em estoque | [Future](https://www.futureelectronics.com/de/p/semiconductors--memory--RAM--static-ram--asynchronous/as6c62256-55pcn-alliance-memory-7029234): US$ 5,88 (4+ un.) | [LCSC C5569983](https://www.lcsc.com/product-detail/C5569983.html): US$ 16,56, 15 em estoque (caro). Usado no Brasil: [HM62256BLP-7 no Mercado Livre](https://produto.mercadolivre.com.br/MLB-2063754431-sram-256k-hm62256blp-7-hm62256-62256-dip-28-_JM), R$ 32,99 (dado de 2023). Qualquer 62256 de 70 ns ou menos serve |
| 74HCT273 (DIP-20) | [Nenotech](https://www.nenotech.com.br/produtos/circuito-integrado-sn74hct273n-dip-20/): SN74HCT273N, R$ 2,70 (R$ 2,54 no Pix), 8 em estoque | [Newark](https://www.newark.com/texas-instruments/sn74hct273n/octal-d-type-flip-flop-74hct273/dp/26AJ9333): US$ 0,73, 950 em estoque | No Mercado Livre e na Achei Componentes aparece quase só o **74HC273** (HC, não HCT): não comprar sem decidir |
| 74HCT139 (DIP-16) | [Digi-Key BR](https://www.digikey.com.br/en/products/detail/texas-instruments/SN74HCT139N/376857): SN74HCT139N, US$ 1,01, ≈ 1.915 em estoque | [Digi-Key, outras regiões](https://www.digikey.de/en/products/detail/texas-instruments/SN74HCT139N/376857): ≈ € 0,86, ≈ 1.500 | **Não achei loja brasileira** com o DIP |
| 74HCT32 (DIP-14) ×2 | [Eletrodex](https://www.eletrodex.net/semicondutores/ci-s-logica/74hct/74hct32-quadruplo-or-port): PTH R$ 2,58, 37 em estoque | [Findchips (TI e outros)](https://www.findchips.com/search/SN74HCT32N): ≈ US$ 0,29 | |
| Soquete PLCC-32 THT | [Eletrodex "Soquete para CI PLCC"](https://www.eletrodex.net/acessorios/semicondutores/soquetes/soquete-para-ci-plcc): a partir de R$ 3,51, tem 32 pinos | [Switch Electronics](https://www.switchelectronics.co.uk/products/32-way-smt-plcc-socket): US$ 0,86, 621 em estoque | Eletrodex tem uma versão SMD separada: **escolher a que não é SMD**. Diâmetro do pino e altura **PENDENTES** (furo 0,8 mm, D36) |
| Soquetes DIP-14/16/20/28 | [Eletrodex torneado](https://www.eletrodex.net/acessorios/semicondutores/soquetes/soquete-para-ci-torneado-6-40-pinos): a partir de R$ 1,96 (14, 16, 20, "28 Largo") | [Eletrodex estampado](https://www.eletrodex.net/acessorios/semicondutores/soquetes/soquete-para-ci-estampado-6-40-pinos): a partir de R$ 0,47 | Para U2: **28 de 600 mil** (largo). Que "Largo" = 600 mil é suposição; conferir na página |
| Capacitor 100 nF (disco, passo 5 mm) ×6 | [Eletrodex disco 50 V](https://www.eletrodex.net/passivos/capacitores/disco/capacitor-de-disco-ceramico-50v): R$ 0,11 | [Eletrodex multicamada 50 V](https://www.eletrodex.net/passivos/capacitores/multicamada/capacitor-multicamada-50v): a partir de R$ 0,25 | Conferir o passo de 5,00 mm |

Observações:

- Eletrodex cobre quase tudo menos a flash, a SRAM e o 74HCT139; o 74HCT273 vem da Nenotech. A flash, o 74HCT139 e (se quiser nova) a SRAM só apareceram em distribuidores do exterior: juntar num pedido só da Digi-Key BR ou da Mouser para pagar um frete.
- Não achei os soquetes PLCC das marcas citadas acima (Mill-Max, Assmann, Winslow) à venda nos resultados.
