---
tipo: atualizável
---

# Pools: onde o dinheiro fica

!!! question "A pergunta desta página"
    Onde fica o dinheiro na Zcash, e o que são as "pools"?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## A ideia: salas separadas

Nas páginas anteriores, falamos de um lado **transparente** e de um lado **blindado**. Falta um detalhe: o lado blindado não é uma sala só. Na Zcash, o dinheiro fica guardado em compartimentos chamados **pools**, que podem ser entendidos como conjuntos de valores.

Imagine um prédio com várias salas:

- uma sala de **paredes de vidro**, em que qualquer pessoa vê quem entrou e quanto tem (a pool **transparente**);
- várias salas **fechadas**, em que ninguém de fora vê o que acontece dentro (as pools **blindadas**).

Cada sala fechada foi construída em uma época, com a técnica disponível naquele momento. Quando a técnica melhora, uma sala nova é inaugurada, e as antigas ficam de lado.

## As pools da Zcash

<figure style="margin:1.5em 0;width:100%">
--8<-- "pools.svg"
<figcaption style="text-align:center;font-size:.8rem;margin-top:.5em">Figura: as pools da Zcash e a situação de cada uma em dezembro de 2026.</figcaption>
</figure>

Segundo uma análise publicada em novembro de 2026, estas são as pools que existiram e a situação de cada uma:

| Pool | Surgiu em | Sistema de provas | Situação em dezembro de 2026 |
|---|---|---|---|
| **Transparente** | Outubro de 2016 (lançamento) | Nenhum | Ativa |
| **Sprout** | Outubro de 2016 (lançamento) | BCTV14 | Valores que ainda estiverem nela deixaram de poder ser gastos com a NU7, de novembro de 2026 |
| **Sapling** | 29 de outubro de 2018 | Groth16 | **Ativa para saídas, fechada para novos depósitos** desde a NU8, de 17 de dezembro de 2026 |
| **Orchard** | 31 de maio de 2022 (NU5) | Halo 2 | Restrita desde a NU6.3, que criou a Ironwood: o valor só pode **sair** |
| **Ironwood** | 28 de julho de 2026 (NU6.3) | Halo 2, o mesmo da Orchard | Ativa |

Em linguagem simples:

- A **Sprout** foi a primeira pool blindada e inaugurou a ideia. Hoje está fechada.
- A **Sapling** tornou as transações blindadas muito mais práticas. Desde dezembro de 2026, está ativa para saídas e fechada para novos depósitos, como explicamos abaixo.
- A **Orchard** usou o Halo 2, que dispensa a cerimônia inicial que vimos na página [Como a privacidade funciona](../trilha-2/06-como-funciona.md).
- A **Ironwood** é a mais recente. Ela reaproveita o desenho da Orchard, com as mesmas chaves e o mesmo sistema de provas, mas é uma pool **separada**, com os seus próprios registros.

!!! warning "Se você tem ZEC antiga"
    Quem guarda ZEC desde os primeiros anos pode ter valores na Sprout. A ZIP 259, que descreve a NU7, confirma que esses valores não podem mais ser gastos. A página [Atualizações da rede e a história do protocolo](../aprofundamento/atualizacoes-de-rede.md) traz um quadro com o que fazer em cada pool antiga e os cuidados contra golpes.

## Por que existem tantas?

Porque a tecnologia de privacidade evolui, e uma rede que quer ser privada precisa se atualizar. Cada pool nova traz melhorias de desempenho, de segurança ou de confiança no sistema.

Isso não significa que existam várias moedas. A ZEC é uma só. O que muda é **em qual sala** ela está guardada naquele momento, e a carteira mostra o seu saldo somado.

Quando o dinheiro passa de uma pool para outra, a quantia **aparece**. É o mesmo princípio que vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md): ao passar do transparente para o blindado, ou o contrário, o valor fica à vista. Por isso, as migrações entre pools costumam ser feitas com cuidado e com apoio da carteira.

## A catraca: o que impede de criar dinheiro falso

Dentro de uma pool blindada, ninguém de fora enxerga os valores individuais. Mas todos os computadores da rede conseguem ver **o total** de cada pool. E há uma regra simples, no estilo de uma **catraca**: uma pool blindada só pode pagar o que já entrou nela. Se um bloco fizesse o total de uma pool ficar negativo, a rede o recusa.

Essa regra, chamada em inglês de *turnstile*, é o que limita o estrago caso uma pool tenha uma falha: mesmo que algo dê errado dentro dela, o máximo que pode sair é o que já havia entrado.

## O que mudou em 2026: da Orchard para a Ironwood

Em 2026, uma falha foi encontrada no circuito de provas da Orchard, como contamos na página [Como a privacidade funciona](../trilha-2/06-como-funciona.md). A resposta foi criar a Ironwood. Em resumo:

1. **A Orchard virou "só saída".** Nenhum valor novo pode entrar nela, mas os valores que já estavam lá podem ser gastos, retirados ou divididos.
2. **O dinheiro novo vai para a Ironwood.** Pagamentos e trocos que antes iam para a Orchard passam a ir para a Ironwood.
3. **Quem tinha saldo na Orchard pode migrá-lo.** Ele sai da Orchard, passa pela catraca e entra na Ironwood. As carteiras compatíveis oferecem esse passo.

Segundo reportagens, não é preciso criar uma carteira nova nem trocar de endereço por causa disso.

## Dezembro de 2026: a vez da Sapling

Em 17 de dezembro de 2026, a atualização **NU8** mudou as regras da Sapling: ela continua **ativa para saídas**, mas está **fechada para novos depósitos**. A regra é a mesma da Orchard: o que já está lá pode sair ou ser dividido, mas nada novo entra.

O motivo é a preparação para os **computadores quânticos**. Segundo a proposta que fez a mudança (ZIP 219), a Sapling não tem como proteger os fundos caso surja um computador quântico capaz de quebrar a sua criptografia. Já a Ironwood foi desenhada para permitir **recuperar** os fundos nesse caso. Por isso, a ideia é que o saldo da Sapling também migre, aos poucos, para a Ironwood.

## E eu, preciso decidir alguma coisa?

Na prática, **quase nada**. A carteira escolhe a pool e usa o endereço unificado (que vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md)) para que você não precise pensar nisso. O que vale fazer:

- **Manter a carteira atualizada**, para que ela acompanhe as mudanças de pool.
- **Seguir os avisos da carteira**, caso ela ofereça migrar um saldo antigo.
- **Desconfiar de quem pedir** que você envie fundos para "migrar" por fora da carteira: migração legítima acontece dentro da carteira, e nunca exige enviar dinheiro a terceiros.


## Fontes

- [What is Zcash? (Chainstack, em inglês)](https://chainstack.com/what-is-zcash/amp/): tabela de pools, datas, sistemas de provas e situação em novembro de 2026; regra de saldo das pools (ZIP 209).
- [Ironwood (documentação, zcash.github.io)](https://zcash.github.io/ironwood/print.html): o que é a Ironwood, como se relaciona com a Orchard, regras da Orchard após a NU6.3 e destino de pagamentos e trocos.
- [Addresses and Value Pools in Zcash (documentação)](https://zcash.readthedocs.io/en/master/rtd_pages/addresses.html): pools, e o que cada tipo de transação revela.
- [Zcash activates Ironwood upgrade (The Block, em inglês)](https://www.theblock.co/news/ecosystems/2026-07-28-zcash-ironwood-upgrade-launching-new-shielded-pool-after-orchard-vulnerability-409934): ativação da Ironwood.
- [What Are Zcash Shielded Pools and How Have They Evolved? (Gemini Cryptopedia, em inglês)](https://www.gemini.com/es/cryptopedia/what-are-zcash-shielded-pools-and-how-have-they-evolved): a Sprout como pool original e a Sapling, de 2018, como avanço de praticidade.
- [Zcash activates Ironwood update (Forklog, em inglês)](https://forklog.com/en/news/zcash-activates-ironwood-update-following-critical-vulnerability): migração feita pelas carteiras.
- [ZIP 219: fim das entradas na Sapling (em inglês)](https://zips.z.cash/zip-0219): regra ativada pela NU8 e motivo da mudança.
- [Zebra 8.0.0 e a ativação da NU8 (Zcash Foundation, em inglês)](https://zfnd.org/zebra-8-0-0-is-out-nu8-activates-on-mainnet-at-block-3-685-000/): o que a NU8 trouxe, incluindo o fechamento da Sapling.
- [Zcash Ironwood upgrade (Galaxy, em inglês)](https://www.galaxy.com/insights/research/zcash-ironwood-upgrade): saída de fundos da Orchard pela catraca (*turnstile*).
- [ZIP 259: implantação da NU7 (em inglês)](https://zips.z.cash/zip-0259): fim das transações de versão 4, que tornou impossível gastar o saldo da Sprout.
