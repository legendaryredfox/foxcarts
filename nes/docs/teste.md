# Teste, foxcarts NES v1.1 (rascunho)

Mesmos quatro passos do Famicom (`famicom/docs/teste.md`), trocando a pinagem para `nes/docs/pinmap.md` (72 pinos). Diferenças:

- Curto 5 V–GND: +5V no pino 36; GND nos pinos 1 e 72.
- Gravação: o `oscr_minimal` tem slot de NES (placa `famicom_nes` ou `completa`); o roteiro de bancada do foxcarts é para o mapper 30 (`oscr_minimal/docs/referencia/teste-de-bancada.md`). **PENDENTE** conferir se o `oscr_minimal/boards/nes` serve para este cartucho.
- Console: o Turbo Game CCE do usuário tem slots de 60 e 72 pinos (D-N4). **Não se sabe se o slot de 72 pinos exige CIC**; testar sem CIC primeiro e, se travar, com o CIC (D-N1).
- CIC: com U7 ou U8 montado, o console deve ligar; sem CIC em NES de carregamento frontal original a tela fica reiniciando.
