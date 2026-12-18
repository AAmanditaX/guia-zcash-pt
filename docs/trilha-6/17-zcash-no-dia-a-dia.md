---
tipo: atualizável
---

# 17. Zcash no dia a dia

!!! question "A pergunta desta página"
    Para que serve a Zcash na vida real?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## Dinheiro que funciona como um envelope

Quando você paga em dinheiro vivo, quem recebe não fica sabendo quanto você tem em casa nem onde gastou ontem. Um pagamento blindado em ZEC tenta trazer essa mesma discrição para a internet.

Nesta página, vemos o que já dá para fazer, os caminhos para usar ZEC onde só se aceita real ou outra moeda, e o que ainda é difícil.

!!! info "Um aviso importante"
    Este guia é educativo. Citar um serviço aqui **não é uma recomendação**. Serviços, taxas, limites e regras mudam, então confira sempre as informações no site oficial e comece com valores pequenos.

## De pessoa para pessoa

É o uso mais simples: as duas pessoas têm uma carteira, e ninguém fica no meio.

- **Receber por um trabalho.** Você envia o seu endereço blindado, e quem contratou paga direto. Ninguém de fora vê o valor.
- **Dividir uma conta.** Quem pagou mostra o código QR da carteira, e os amigos enviam a parte deles.
- **Mandar dinheiro para longe.** O envio funciona do mesmo jeito para a cidade vizinha ou para outro país.
- **Fazer uma doação.** Dá para apoiar uma causa ou uma pessoa que cria conteúdo sem expor quanto você doou. O [LiveZEC](https://livezec.app), por exemplo, é uma ferramenta de doações para *streamers*, listada entre os projetos da Zcash Brasil.

### O bilhete dentro do envelope

Em um pagamento blindado, você pode escrever um **memorando**, uma mensagem curta que segue protegida junto com o valor. É útil para dizer do que se trata: "aluguel de dezembro", "pedido 42", "feliz aniversário".

O memorando só funciona entre endereços blindados. Para um endereço transparente, não há como enviar.

## Para quem vende

Uma loja ou um profissional pode receber ZEC direto na própria carteira. Para organizar os pedidos, existem ferramentas como a **CipherPay**, que cria links de pagamento com o preço em reais e avisa quando o valor chega.

A Zcash Brasil publicou um [tutorial em português](https://zcashbrazil.substack.com/p/tutorial-cipherpaycomo-receber-em). Os pontos principais:

- **Crie uma carteira só para a loja.** A CipherPay pede uma **chave de visualização completa**, que mostra os pagamentos, mas não permite gastar. Com uma carteira separada, os seus gastos pessoais ficam fora disso. Veja a [página 13](../trilha-5/13-chaves-de-visualizacao.md).
- **A frase-semente nunca entra nessa história.** Se alguém pedir, é golpe.
- **Há uma taxa.** Segundo o tutorial, de novembro de 2026, o serviço cobra 1% por pagamento.

## Quando o outro lado não aceita ZEC

Poucos lugares aceitam ZEC diretamente. A solução é ter um "tradutor" no meio: você envia ZEC, e a outra pessoa recebe na moeda dela. Veja dois caminhos.

### Caminho 1: NEAR Intents, dentro da carteira

O **NEAR Intents** é um serviço que troca uma criptomoeda por outra. Funciona como um pedido em voz alta na feira: você diz o que tem e o que quer, vários participantes disputam quem oferece o melhor preço, e um programa na blockchain garante a entrega.

Ele aparece dentro das carteiras em duas formas:

- **Troca (*swap*):** transforma outra criptomoeda em ZEC, ou ZEC em outra criptomoeda. Está na **Noir**, na **Vizor**, na **Zingo**, na **Zkool** e na **Zodl**. Veja a comparação na [página 7](../trilha-3/07-carteira.md) e o passo a passo na [página 10](../trilha-3/10-como-obter-zec.md).
- **CrossPay:** é uma função da **Zodl**. Você paga com ZEC, e a outra pessoa recebe em outra moeda, entre dezenas de opções.

Segundo a Zodl, no CrossPay o valor sai direto do seu saldo blindado, então o seu endereço e o seu saldo na Zcash não ficam públicos. Já o recebimento segue as regras da outra rede, que em geral são públicas.

!!! warning "Confira três vezes"
    Antes de confirmar, verifique a **moeda**, a **rede** e o **endereço** de destino. Um envio para a rede errada pode não ter volta. Se a troca falhar, a devolução costuma ser automática, para o endereço de reembolso, mas alguns casos dependem de um pedido manual à equipe da NEAR.

### Caminho 2: 0xramp, entre ZEC e reais

A [**0xramp**](https://0xramp.app/) é uma plataforma que liga criptomoedas a moedas locais, como o real. No site, dá para:

| Opção | O que acontece |
|---|---|
| **Trocar** (*swap*) | Troca ZEC por outras criptomoedas, e vice-versa, pelo NEAR Intents. |
| **Comprar** | Você paga com Pix e recebe ZEC. |
| **Vender** | Você envia ZEC e recebe um Pix. |
| **Pagar com QR** | Você envia ZEC, e um parceiro paga o Pix de quem está vendendo. Está em fase de testes. |

Segundo a documentação, a 0xramp não guarda o seu dinheiro nem as suas chaves. Nas operações em reais, quem paga ou recebe o Pix é um **comerciante independente** da rede P2P.me. Por isso, o caminho tem várias etapas: a ZEC vira uma moeda digital atrelada ao dólar (USDC), e ela vira reais.

**Antes de usar, saiba que:**

- **O caminho não é blindado de ponta a ponta.** A ZEC passa por endereços **transparentes**, e o valor fica público. Ao comprar, você recebe em um endereço que começa com *t* e precisa **blindar** o saldo depois, como vimos na [página 5](../trilha-2/05-enderecos.md).
- **O outro lado vê os dados do Pix.** Ao comprar, o comerciante vê o que o banco mostra sobre quem pagou. Ao vender, ele vê a sua chave Pix.
- **O banco pode estranhar.** Como o Pix vai para uma pessoa desconhecida, ou vem dela, o banco pode bloquear a conta para análise. A documentação explica que isso pode atingir a conta inteira e que a 0xramp não tem como desfazer.
- **Para pagar com QR, o Pix precisa ser estático.** É aquele código fixo, sem valor gerado na hora. Confirme com quem vende **antes** de enviar a ZEC.
- **Existem limites e custos.** Contas novas não podem comprar até passar por uma verificação ou ter histórico de uso, e o limite inicial de venda é baixo. A plataforma diz não cobrar taxa própria, mas as etapas do caminho têm custos, que aparecem antes da confirmação.
- **Confira o endereço do site:** é **0xramp.app**, com o número zero e a letra x. Existem nomes parecidos.

A Zcash Brasil tem um [passo a passo em português](https://zcashbrazil.substack.com/p/como-trocar-zec-por-pix-sem-corretora).

!!! note "Transparência"
    A 0xramp recebe uma subvenção da Zcash Community Grants, e um dos seus criadores também lidera a Zcash Brasil. A autora deste guia, Amanda Camargo, faz parte do time de contribuidores da Zcash Brasil.

## Qual caminho para cada situação

| Eu quero... | Caminho | Fica blindado? |
|---|---|---|
| Pagar alguém que usa Zcash | Direto, de carteira para carteira | Sim, entre endereços blindados |
| Pagar alguém que usa outra criptomoeda | CrossPay, na Zodl | Do seu lado, sim, segundo a Zodl. Do outro, depende da rede |
| Pagar um Pix com ZEC | 0xramp, "Pagar com QR" (em testes) | Não |
| Transformar ZEC em reais | 0xramp ou corretora | Não |

## O que ainda é difícil

- **Poucos lugares aceitam ZEC** diretamente no Brasil.
- **O preço varia.** O valor em reais pode mudar entre o dia em que você recebe e o dia em que gasta.
- **Trocar leva alguns minutos** e tem custos. Em valores pequenos, eles pesam mais.
- **Cada passagem por um endereço transparente ou por um banco deixa rastros.** Quanto mais tempo o valor fica no lado blindado, melhor para a privacidade.
- **Não dá para desfazer um envio.** Teste antes com pouco.

Para dúvidas sobre impostos ou regras, procure as fontes oficiais ou um profissional. Este guia não trata desses temas.

---

**Anterior:** [16. Participar da comunidade](16-participar-da-comunidade.md) · **Próxima:** [18. Tecnologia explicada](18-tecnologia-explicada.md)

## Fontes

- [Como usar o campo de memorando (suporte da Zodl, em inglês)](https://support.zodl.com/article/41-using-the-zcash-memo-field): o que é e quando funciona.
- [CrossPay: como gastar ZEC (suporte da Zodl, em inglês)](https://support.zodl.com/article/24-using-crosspay-to-spend-zec): pagamento em outras moedas pelo NEAR Intents, saída do saldo blindado e cuidados.
- [Reembolso de uma troca (suporte da Zodl, em inglês)](https://support.zodl.com/article/10-refunding-a-swap): quando a devolução é automática e quando precisa ser pedida.
- [Documentação da 0xramp (em inglês)](https://docs.0xramp.app/): funções e etapas. Veja também as páginas sobre [privacidade](https://docs.0xramp.app/privacy), [bloqueio bancário](https://docs.0xramp.app/bank-freeze-risk), [pagamento com QR](https://docs.0xramp.app/pay-with-qr), [limites](https://docs.0xramp.app/limits-verification) e [taxas](https://docs.0xramp.app/fees-quotes).
- [Como Trocar ZEC por Pix Sem Corretora (Zcash Brasil)](https://zcashbrazil.substack.com/p/como-trocar-zec-por-pix-sem-corretora): tutorial da 0xramp em português, com custos e o que fica público, de dezembro de 2026.
- [Como Receber em Zcash na Sua Loja (Zcash Brasil)](https://zcashbrazil.substack.com/p/tutorial-cipherpaycomo-receber-em): tutorial da CipherPay em português, de novembro de 2026.
- [Grant Application: 0xramp (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/57892): pedido de subvenção, equipe e escopo do projeto.
- [Zcash Brazil 2027 (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/60009): informa quem lidera a Zcash Brasil e quem desenvolve a 0xramp.
- [Zcash Brasil (site oficial)](https://zcashbr.com/): LiveZEC e 0xramp entre os projetos da comunidade.
