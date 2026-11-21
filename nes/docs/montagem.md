# Montagem, foxcarts NES v1.1 (rascunho)

Nada disto foi executado: a placa não foi fabricada. Igual ao Famicom (`famicom/docs/montagem.md`), com estas diferenças:

1. Soldar primeiro os capacitores C1–C8 (100 nF), depois os soquetes do menor para o maior: U8 (DIP-8), U5/U6 (DIP-14), U4/U7 (DIP-16), U3 (DIP-20), U2 (DIP-28), U1 (soquete PLCC-32 THT; o chip PLCC entra no soquete com o chanfro do canto no pino 1, com extrator de PLCC). Pino 1 pela marca do soquete.
2. **CIC: só um dos dois.** U7 (CIC original, DIP-16) **ou** U8 (ATtiny13A com firmware de CIC, DIP-8). Os dois soquetes podem ficar na placa, mas só um chip entra (D-N1). Programar o ATtiny **fora do cartucho** (Arduino como ISP); o firmware não vem neste repositório.
3. Jumpers JP1 (espelhamento) e JP2 (1-screen): ver `famicom/docs/montagem.md`; estado de fábrica ainda PENDENTE (D8, D13).
4. Antes de colocar qualquer CI: testes sem energia de `nes/docs/teste.md`.
