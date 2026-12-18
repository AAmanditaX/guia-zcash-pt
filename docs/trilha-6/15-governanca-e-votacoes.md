---
tipo: atualizável
---

# 15. Como a Zcash decide: governança e votações

!!! question "A pergunta desta página"
    Quem decide o que muda na Zcash, e como funcionam as votações?

*Tempo de leitura: 10 minutos · Última revisão: dezembro de 2026*

## A ideia: não há um dono, há um processo

Em uma empresa, quem decide é a diretoria. Em um banco, é o banco. Na Zcash, não existe uma pessoa ou uma organização que possa mudar as regras sozinha. O que existe é um **processo aberto**, em que qualquer pessoa pode propor, ler e comentar, e em que várias organizações independentes cuidam de partes diferentes do trabalho (veja a [página 11](../trilha-4/11-quem-cuida-da-zcash.md)).

Esse processo tem etapas:

<figure style="margin:1.5em 0;width:100%">
--8<-- "caminho-decisao.svg"
<figcaption style="text-align:center;font-size:.8rem;margin-top:.5em">Figura: o caminho de uma mudança na Zcash, da proposta à ativação.</figcaption>
</figure>

Um ponto importante, que costuma gerar confusão: **uma votação, sozinha, não muda a rede**. As mudanças passam pelo processo de ZIPs e por uma atualização de rede. As consultas funcionam como **sinais consultivos**: a própria Zcash Foundation diz que o processo do ZCAP "ajuda a informar discussões mais amplas da comunidade, em vez de determinar resultados por si só", e a consulta sobre a NU7 foi descrita como uma votação de opinião, que não altera as regras da rede.

## Duas perguntas diferentes

Quando se fala de "governança" na Zcash, há dois assuntos que se misturam:

- **O dinheiro:** como o fundo de desenvolvimento é dividido e quem decide quais trabalhos recebem.
- **O protocolo:** quais mudanças entram nas próximas atualizações da rede.

As duas coisas usam ferramentas parecidas (propostas, debate e votações consultivas), mas são decisões separadas.

## O dinheiro: de onde vem e quem decide

Parte de cada bloco novo é separada para financiar o desenvolvimento da Zcash. Esse arranjo está na **ZIP 1016**, que entrou em vigor na atualização de rede NU6.1, em novembro de 2025. Ele vale até a **terceira divisão da recompensa de bloco** (o *halving*), por volta de novembro de 2028.

| | **Zcash Community Grants (ZCG)** | **Fundo controlado por coinholders** |
|---|---|---|
| **Fatia da recompensa de bloco** | 8% | 12% |
| **Quem decide** | Um comitê eleito pelo ZCAP, com mandatos de um ano | Os coinholders, por votação |
| **Para que serve** | Financiar trabalho **proposto**, pago conforme as etapas são cumpridas | Pagar por trabalho que **já foi feito** (subvenções retroativas) |
| **Quem administra os valores** | A Financial Privacy Foundation (FPF) | Organizações que guardam as chaves do fundo em conjunto, seguindo as decisões dos coinholders |
| **Como funciona o pedido** | Solicitação no GitHub, com discussão no fórum | Votações a cada três meses, segundo a ZIP 1016 |

Alguns detalhes úteis:

- **O comitê da ZCG** é escolhido por um painel da comunidade chamado **ZCAP** (veja abaixo). As cadeiras são preenchidas em duas eleições por ano, em junho e em dezembro, e cada mandato dura um ano. O comitê tem cinco membros. A composição atual do comitê está na página da ZCG no OpenZcash.
- **Para pedir uma subvenção na ZCG**, a pessoa segue as instruções do site da ZCG. O comitê recomenda que quem pensa em se candidatar converse antes no fórum, para receber a opinião da comunidade.
- **A ZCG publica atas** das reuniões do comitê no fórum, com o link para o painel de acompanhamento das subvenções.
- **O prazo é definido.** Se nada novo for aprovado, depois da divisão da recompensa (*halving*) de 2028 a recompensa volta a ir inteira para quem minera.

## Os painéis: o ZCAP e os outros

O **ZCAP** (*Zcash Community Advisory Panel*, ou Painel Consultivo da Comunidade Zcash) é um grupo de pessoas da comunidade, organizado pela Zcash Foundation. Ele dá opinião sobre temas importantes, ajuda a medir o sentimento da comunidade e elege os membros da comunidade no comitê da ZCG. Pode entrar quem cumpre ao menos um critério, como ser ou ter sido membro do comitê da ZCG, ter concluído mais da metade de uma subvenção ou ser frequentador antigo do fórum, com os selos "Aficionado" ou "Regular", e preencher o formulário de adesão.

Além do ZCAP, outros grupos podem rodar as mesmas perguntas com suas comunidades e publicar os resultados no fórum. Na votação sobre a atualização NU7, por exemplo, o convite foi aberto ao Engineering Caucus, à ZecHub, à **Zcash Brasil**, à Zcash Español, à Zcash Türkiye e a outros.

A **Zcash Brasil** é a comunidade brasileira de Zcash.

## As votações de coinholders

Um **coinholder** é quem tem ZEC. Nas votações de 2026, quem tem ZEC pôde votar com o próprio saldo. Em linhas gerais:

1. **Foto do saldo (*snapshot*).** Num momento anunciado, a rede registra os saldos elegíveis. Mover o dinheiro depois não muda o direito de votar naquela consulta.
2. **Só conta o saldo blindado.** Na votação sobre a NU7, só valiam fundos blindados e gastáveis na pool **Ironwood**. Saldo em endereço transparente não contava, e cada consulta anuncia as próprias regras de elegibilidade.
3. **Peso pelo saldo.** Quanto mais ZEC, maior o peso do voto.
4. **Privacidade.** A votação roda numa cadeia criada para isso pela Valar Group. Os votos são criptografados, e nenhum validador sozinho consegue descobrir quem votou em quê. O saldo de cada pessoa não é exibido junto com o voto.
5. **Pela carteira.** A **Zodl** passou a oferecer a votação dentro do aplicativo, e a consulta sobre a NU7 foi a primeira de coinholders feita pela Zodl.

As consultas são organizadas em conjunto por cinco grupos: Project Tachyon, Valar Group, Zcash Foundation, Zodl e Shielded Labs.

!!! note "Participar é opcional"
    Votar não é necessário para usar a Zcash. A página [10](../trilha-3/10-como-obter-zec.md) e a [7](../trilha-3/07-carteira.md) continuam valendo para quem só quer guardar e enviar ZEC.

## Dois exemplos de 2026

### A votação da NU7 (agosto e setembro)

Foi a primeira consulta de coinholders feita pela Zodl. O saldo foi registrado em 24 de agosto de 2026 e a votação terminou em 14 de setembro. Participaram quase 2,4 milhões de ZEC, cerca de dois terços da pool Ironwood elegível. Cerca de 99,9% dos votos foram a favor de reduzir o intervalo entre blocos de 75 para 25 segundos, e cerca de 98,9% preferiram manter a regra atual de divisões da recompensa (*halvings*). A consulta foi descrita como **de opinião**: ela não alterou as regras da rede por si só.

### O futuro dos 8% da ZCG (novembro e dezembro)

Entre 16 e 30 de novembro, coinholders e painéis da comunidade votaram quatro propostas sobre os 8% que hoje vão para a ZCG. Cada pergunta era sim ou não, então uma pessoa podia apoiar mais de uma. Os resultados foram publicados no [Fórum da Comunidade Zcash](https://forum.zcashcommunity.com/t/nu7-1-polling-results/59819) em 1.º de dezembro:

| Proposta | Apoio entre os coinholders |
|---|---|
| Criar o cofre *Future Dev and Legal Defense Fund* para receber os 8% | cerca de 99,2% |
| Encerrar a ZCG | cerca de 92,3% |
| Manter como está | rejeitada por cerca de 97,6% |
| Renomear como *Zcash Adoption Pool* | cerca de 1% |

Participaram cerca de 2,3 milhões de ZEC por pergunta, aproximadamente 13,5% da oferta em circulação.

**O que disse o ZCAP.** A consulta do painel terminou em 1.º de dezembro, e 146 dos 202 membros aptos votaram (72%). Cada pergunta foi avaliada de forma independente, e quem votou podia apoiar propostas que se contradizem. Os números a seguir são os publicados pela Zcash Foundation:

| Pergunta | Apoiam | Contra | Abstenção |
|---|---|---|---|
| Encerrar a ZCG, sem novas subvenções, e enviar o que sobrar ao cofre | 20,0% | 73,8% | 6,2% |
| Criar o cofre para os 8% e manter a ZCG, com 50 mil ZEC para o NSM | 54,1% | 34,9% | 11,0% |
| Renomear como *Zcash Adoption Pool* | 44,8% | 42,1% | 13,1% |
| Manter o financiamento e a operação atuais da ZCG até a divisão da recompensa de 2028 | 59,6% | 30,8% | 9,6% |
| Reduzir o intervalo entre blocos de 25 para 20 segundos, se for seguro | 72,4% | 11,7% | 15,9% |

A própria Zcash Foundation descreve a consulta do ZCAP como **consultiva**: ela "ajuda a informar discussões mais amplas da comunidade, em vez de determinar resultados por si só", e seus resultados serão considerados junto com os dos demais grupos de consulta. A página da Fundação traz apenas os números do ZCAP.

A **Zcash Brasil** foi representada por **18 membros votantes**.

**O que disseram os organizadores.** No comunicado publicado no Fórum em 1.º de dezembro, os cinco grupos organizadores afirmaram que havia **"consenso aproximado"** (*rough consensus*) para seguir com duas propostas. O OpenZcash define esse termo como "apoio amplo, não unanimidade".

- **Criar o cofre para os 8%.** Segundo o comunicado, foi a única proposta sobre o fundo apoiada tanto pelos coinholders (99,2%) quanto pelos painéis: teve maioria em quatro dos cinco, e houve empate na ZecHub. A ZCG continua existindo, com os recursos que já tem. O comunicado também reconhece que a maior parte dos painéis deu apoio igual ou maior a manter o financiamento atual da ZCG, opção que teve 1,2% entre os coinholders.
- **Reduzir o intervalo entre blocos para 20 segundos.** Teve 98,5% de apoio entre os coinholders e maioria nos cinco painéis, de 66,7% a 88,9%. Mineradores responsáveis por 22,2% dos blocos sinalizaram oposição, e quase todos os demais não se manifestaram.

Por isso, os organizadores consideraram desnecessária uma segunda rodada de votação.

!!! info "O que aconteceu depois"
    A consulta foi chamada de NU7.1, mas o cofre acabou entrando na atualização **NU8**, ativada em **17 de dezembro de 2026**. Desde então, os 8% vão para o cofre, e a ZCG deve transferir 50 mil ZEC para o Mecanismo de Sustentabilidade da Rede (NSM) em até 30 dias. As regras de retirada do cofre e a forma de gastar o dinheiro dependem de uma proposta futura. A proposta do cofre é a [**ZIP 1018**](https://zips.z.cash/zip-1018).

    Os **blocos a cada 20 segundos** não entraram na NU8. A proposta (ZIP 223) continua como rascunho, como mostra a [página 18](18-tecnologia-explicada.md).

Esse exemplo mostra bem o funcionamento: a comunidade debate, as consultas medem o apoio, as equipes preparam o software e só a atualização de rede torna a mudança realidade.

### A eleição da ZCG (dezembro)

Entre 3 e 17 de dezembro, o ZCAP elegeu três dos cinco membros do comitê da ZCG. Havia 18 candidaturas, e cada pessoa podia aprovar quantos nomes quisesse. Os três mais votados foram reeleitos:

| Candidatura | Aprovações |
|---|---|
| Zerodartz | 71 (61,2%) |
| Hanh | 65 (56,0%) |
| Artkor | 60 (51,7%) |

Os três cumprem mandato de 1.º de janeiro a 31 de dezembro de 2027. O resultado completo, com todas as candidaturas, foi publicado pela Zcash Foundation no fórum.

## Como acompanhar

- **Fórum da Comunidade Zcash:** cronogramas, perguntas, instruções e resultados de cada votação.
- **[OpenZcash](https://openzcash.org/zcg)**, com os dados de financiamento e votações, e os links para as fontes originais.
- **O painel e as atas da ZCG:** pedidos, valores e reuniões.
- **A carteira Zodl:** quando há uma consulta aberta, é por ela que se pode votar com o saldo blindado.
- **A Zcash Brasil:** a comunidade brasileira de Zcash pode rodar as mesmas perguntas com o seu painel e publicar os resultados.

## Cuidados ao ler sobre governança

- **Veja a data.** O assunto muda semana a semana. Esta página é de dezembro de 2026.
- **Resultado não é regra.** Uma consulta com 99% de apoio ainda não mudou nada na rede até a atualização acontecer.
- **Leia a pergunta.** Em várias consultas, cada pergunta é um sim ou não separado, então os percentuais não somam 100%.
- **Compare as fontes.** Notícias resumem. Para conferir números e prazos, vá ao fórum e às ZIPs.

---

**Anterior:** [14. Onde acompanhar a Zcash](../trilha-4/14-onde-acompanhar.md) · **Próxima:** [16. Participar da comunidade](16-participar-da-comunidade.md)

## Fontes

**Processo e financiamento**

- [ZIP 1016: Community and Coinholder Funding Model (espelho, em inglês)](https://zcash-zips-qedit.netlify.app/zip-1016): 8% e 12% até a terceira divisão da recompensa (*halving*), fundo controlado por coinholders e votações trimestrais.
- [NU6.1: Coinholder-Directed Retroactive Grants Program (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/nu6-1-coinholder-directed-retroactive-grants-program/51713): contexto da ZIP 1015, da ZIP 1016, da NU6.1 e do programa de subvenções retroativas.
- [Zcash (Blockworks Token Transparency, em inglês)](https://blockworks.com/token-transparency/filing/zcash): ativação da NU6.1 em 24 de novembro de 2025 e o fundo controlado por coinholders.
- [ZCG Grants: Guidance for Non-Technical Applications (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcg-grants-guidance-for-non-technical-applications/52214): comunicado do comitê da ZCG, com a recomendação de conversar no fórum antes de se candidatar.
- [Zcash Community Grants Meeting Minutes 1/5/2026 (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcash-community-grants-meeting-minutes-1-5-2026/54163): exemplo de ata, com o link para o painel de acompanhamento.
- [ZCG and Governance (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcg-and-governance/53562): continuidade da ZIP 1016 e fim das fatias em novembro de 2028.

**Painéis**

- [Expanding the Zcash Community Advisory Panel (formulário da Zcash Foundation, em inglês)](https://form.jotform.com/251615618383056): o que é o ZCAP, seu papel na eleição da ZCG e critérios de adesão.
- [ZCAP Poll Now Open: June ZCG Election (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcap-poll-now-open-june-zcg-election/51511): eleição do comitê da ZCG pelo ZCAP e mandato de um ano.
- [ZCAP Poll Opened: Dev Fund Poll (2025) (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcap-poll-opened-dev-fund-poll-2025/50903): caráter consultivo das votações.
- [Community Polling on Funding Model ZIPs (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/community-polling-on-funding-model-zips/50617/247): critérios de adesão ao ZCAP.

**Votações de coinholders**

- [NU7 Sentiment Polling: Questions for Community Review & Coinholder Voting via Zodl (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/nu7-sentiment-polling-questions-for-community-review-coinholder-voting-via-zodl/55713): primeira consulta pela Zodl e grupos que podem rodar as perguntas.
- [Zcash holders back 25-second blocks in NU7 vote (crypto.news, em inglês)](https://crypto.news/zcash-holders-back-25-second-blocks-in-nu7-vote/): saldo registrado em 24 de agosto, cadeia da Valar Group, participação e resultados.
- [NU7.1 Polling Results (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/nu7-1-polling-results/59819): resultados de cada grupo e, na [mensagem 14](https://forum.zcashcommunity.com/t/nu7-1-polling-results/59819/14), o comunicado dos cinco grupos organizadores, de 1.º de dezembro de 2026.
- [ZIP 1018: Future Dev and Legal Defense Fund Lockbox (zips.z.cash, em inglês)](https://zips.z.cash/zip-1018): rascunho da proposta do cofre e da transferência de 50 mil ZEC ao NSM.
- [ZCAP Poll Now Open: ZCG Election – December 2026 (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcap-poll-now-open-zcg-election-december-2026/59894): regras da eleição de dezembro e, na [mensagem 16](https://forum.zcashcommunity.com/t/zcap-poll-now-open-zcg-election-december-2026/59894/16), o resultado publicado pela Zcash Foundation em 17 de dezembro de 2026.
- [Zebra 8.0.0 e a ativação da NU8 (Zcash Foundation, em inglês)](https://zfnd.org/zebra-8-0-0-is-out-nu8-activates-on-mainnet-at-block-3-685-000/): inclusão do cofre dos 8% (ZIP 1018) na NU8.
- [Governance (OpenZcash, em inglês)](https://openzcash.org/governance): resultados da consulta de 16 de novembro a 1.º de dezembro de 2026 (coinholders e ZCAP), situação da NU 7.1 (ativação pendente), o anúncio do consenso aproximado e os 50 mil ZEC para o NSM, previstos no rascunho.
- [Zcash Community Grants (OpenZcash, em inglês)](https://openzcash.org/zcg): cadeiras do comitê, eleição de dezembro de 2026 e as fatias de 8% e 12%.
- [ZCG Committee (OpenZcash, em inglês)](https://openzcash.org/zcg/committee): eleições semestrais pelo ZCAP, mandatos e atas.
- [ZCAP Polling Results: NU7.1 (Zcash Foundation, em inglês)](https://zfnd.org/zcap-polling-results-nu7-1/): resultados do ZCAP publicados em 1.º de dezembro de 2026, participação de 146 dos 202 membros e caráter consultivo.
- [Zcash Coinholders Back Lockbox for 8% of New ZEC Allocation (TokenPost, em inglês)](https://www.tokenpost.com/news/technology/66295): resultados de 1.º de dezembro de 2026, ZCAP e próximos passos.
- [Zcash Could End Flow of Block Rewards to Community Grants as Polls Open Nov. 16 (Unchained, em inglês)](https://unchainedcrypto.com/zcash-could-end-flow-of-block-rewards-to-community-grants-as-polls-open-nov-16/): proposta em discussão e calendário das votações.
