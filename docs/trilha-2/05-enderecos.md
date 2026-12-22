---
tipo: estável
---

# Endereços transparentes e blindados

!!! question "A pergunta desta página"
    Qual a diferença entre um endereço transparente e um blindado, e o que cada um mostra?

*Tempo de leitura: 6 minutos · Última revisão: novembro de 2026*

## Cartão-postal e carta lacrada

Imagine duas formas de mandar uma mensagem pelo correio.

O **cartão-postal** viaja aberto. Qualquer pessoa que o segure no caminho consegue ler o que está escrito e ver quem o enviou e quem vai receber.

A **carta lacrada** viaja dentro de um envelope. O carteiro sabe que uma carta foi enviada, mas não lê o conteúdo.

Na Zcash, os dois jeitos existem:

- O **endereço transparente** é o cartão-postal. Funciona como no Bitcoin: os detalhes da transação ficam visíveis a todos.
- O **endereço blindado** é a carta lacrada. Os detalhes ficam protegidos por criptografia.

<figure style="margin:1.5em 0;width:100%">
--8<-- "cartao-e-carta.svg"
<figcaption style="text-align:center;font-size:.8rem;margin-top:.5em">Figura: o cartão-postal mostra tudo; a carta lacrada protege o conteúdo.</figcaption>
</figure>

## O que cada tipo mostra

O que a blockchain deixa à vista depende do tipo de endereço de quem envia e de quem recebe:

| Transação | O que fica visível |
|---|---|
| **Transparente → transparente** | Endereços e valor, para todos |
| **Transparente → blindado** (chamado de "blindar") | O valor e o endereço transparente de quem envia ficam visíveis |
| **Blindado → transparente** (chamado de "desblindar") | O valor e o endereço transparente de quem recebe ficam visíveis |
| **Blindado → blindado** | Quem enviou, quem recebeu e o valor ficam protegidos |

<figure style="margin:1.5em 0;width:100%">
--8<-- "quem-ve-o-que.svg"
<figcaption style="text-align:center;font-size:.8rem;margin-top:.5em">Figura: o que fica à vista conforme o tipo de endereço de quem envia e de quem recebe.</figcaption>
</figure>

Em todos os casos, a **taxa** da transação aparece, e o fato de que ela aconteceu continua registrado. O que muda é o que o caderno da praça deixa ler sobre as pessoas envolvidas.

!!! tip "Para guardar"
    Quanto mais a movimentação acontece **dentro do lado blindado**, mais proteção ela tem. As passagens entre os dois lados revelam informação, por isso é bom saber quando elas acontecem.

## A privacidade é uma escolha

Nada obriga ninguém a usar um tipo ou outro. Algumas carteiras, como a Zodl, pedem que você passe o saldo transparente para o lado blindado antes de gastá-lo. O endereço transparente continua útil com serviços que ainda não aceitam o blindado. O suporte a cada tipo varia entre carteiras e serviços, e isso muda com o tempo.

Há ainda uma razão coletiva: quanto mais gente usa o lado blindado, mais cada transação se mistura às demais, e isso protege também quem usa.

## Um recado dentro da carta: o campo de memorando

Quando se envia valores para um endereço blindado, é possível anexar um **memorando**: uma mensagem de texto curta (até 512 bytes), também protegida por criptografia, que só quem envia, quem recebe e quem tiver uma chave de visualização consegue ler. Pense num bilhete dentro do envelope lacrado.

## Mostrar só o que você quer: a chave de visualização

Privacidade não significa que ninguém jamais possa ver nada. Quem tem uma carteira blindada também pode gerar uma **chave de visualização**, que dá a outra pessoa o direito de **ver** as transações daquela carteira, **sem poder gastar o dinheiro**. Existem dois tipos: a chave de **entrada**, que mostra apenas o que entra, e a chave **completa**, que mostra o que entra e o que sai.

É como entregar a alguém de confiança uma cópia da chave da janela, e não a do cofre: ela pode olhar lá dentro, mas não pode mexer em nada. Assim, você decide **quem vê o quê**. Mais detalhes e cuidados na página [Chaves de visualização](../trilha-5/13-chaves-de-visualizacao.md).

## Um endereço só, vários tipos

À medida que a Zcash evoluiu, passaram a existir mais de um tipo de endereço blindado. Para evitar que o usuário precise escolher entre eles, foi criado o **endereço unificado** (que começa com *u1*): um único endereço que reúne os tipos disponíveis, e a carteira cuida do resto. Para a maioria das pessoas, isso significa que basta compartilhar um endereço só.

Uma proposta ainda em rascunho prevê dois novos começos, para que se perceba a diferença só de olhar: *zu*, para endereços que só recebem do lado blindado, e *tu*, para os que também aceitam o transparente. Enquanto ela não é aprovada, vale o *u1*.

## E agora?

Já vimos o que a carta lacrada esconde. Na próxima página, vamos entender **como** isso é possível: como a rede consegue conferir que a transação está correta sem abrir o envelope.


## Fontes

- [Addresses and Value Pools in Zcash (documentação)](https://zcash.readthedocs.io/en/latest/rtd_pages/addresses.html): o que fica visível em cada tipo de transação, taxas e memorando.
- [Zcash Basics (documentação)](https://zcash.readthedocs.io/en/latest/rtd_pages/basics.html): endereços transparentes e blindados, privacidade opcional e chave de visualização.
- [ZIP 316: Unified Addresses and Unified Viewing Keys](https://zips.z.cash/zip-0316): endereço unificado, chaves de visualização (de entrada e completa) e situação das revisões.
- [Shielding transparent ZEC (suporte da Zodl, em inglês)](https://support.zodl.com/article/36-shielding-transparent-zec): a carteira pede que o saldo seja blindado antes de ser gasto.
