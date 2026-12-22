---
tipo: atualizável
---

# ZIPs explicadas

!!! question "A pergunta desta página"
    O que é uma ZIP, como ela nasce e o que dizem as ZIPs que mais afetam quem usa uma carteira?

*Tempo de leitura: 9 minutos · Última revisão: dezembro de 2026*

## O que é uma ZIP

Pense em um condomínio. Quando alguém quer mudar uma regra, como o horário da piscina, não basta pendurar um aviso. A pessoa escreve a proposta, ela é discutida em assembleia e, se houver acordo, entra no regimento.

Na Zcash, essa proposta escrita se chama **ZIP**, sigla de *Zcash Improvement Proposal* (proposta de melhoria da Zcash). Segundo a ZIP 0, que descreve o próprio processo, uma ZIP serve para:

- **propor** uma função nova ou uma mudança;
- **recolher a opinião** da comunidade sobre um tema;
- **registrar** as decisões de projeto, com os motivos de cada escolha.

Qualquer pessoa pode propor uma ZIP. Todas são públicas, e o histórico de cada mudança no texto fica guardado. Por isso, as ZIPs são a fonte mais confiável sobre o que a Zcash faz e por quê, e este guia as cita em quase todas as páginas.

## O caminho de uma ZIP

1. **A ideia vai para o Fórum.** A ZIP 0 recomenda discutir a ideia publicamente antes de escrever: talvez ela já tenha sido debatida, ou talvez não sirva para todo mundo.
2. **O rascunho vai para o GitHub.** Quem propõe escreve o texto no formato das ZIPs e o envia ao repositório público.
3. **Os editores dão um número.** Um grupo de **editores de ZIPs** confere se o texto está completo e coerente e atribui o número. Quem propõe não pode escolher o próprio número.
4. **A comunidade discute.** As pessoas autoras buscam acordo e devem registrar também as opiniões contrárias.
5. **A mudança chega à rede.** Se a ZIP muda as regras da rede, ela só passa a valer quando entra em uma **atualização de rede** e chega ao bloco de ativação (veja a página [Atualizações da rede e a história do protocolo](../aprofundamento/atualizacoes-de-rede.md)).

## Os status: em que fase a ZIP está

Toda ZIP mostra um **status** no topo. É a informação mais importante para quem lê, porque diz se aquilo é uma ideia, uma decisão ou uma regra em vigor.

| Status | Em inglês | O que significa |
|---|---|---|
| Reservada | *Reserved* | O número foi guardado, mas o texto ainda não foi publicado. |
| Rascunho | *Draft* | Ainda em discussão. **Não é uma decisão.** |
| Proposta | *Proposed* | Passou por discussão e tem um acordo inicial da comunidade. |
| Ativa | *Active* | Em uso. Comum em ZIPs de processo e em padrões de carteiras. |
| Implementada | *Implemented* | Já está no programa de algum nó, mas ainda não foi ativada na rede. |
| Final | *Final* | Implementada **e** ativada na rede. |
| Retirada | *Withdrawn* | As pessoas autoras desistiram da proposta. |
| Rejeitada | *Rejected* | Ficou um ano sem avanço. Pode voltar se o trabalho for retomado. |
| Obsoleta | *Obsolete* | Não vale mais, em geral porque outra ZIP a substituiu. |

!!! tip "Uma ZIP pode ter várias versões"
    Algumas ZIPs ganham **revisões** ao longo do tempo, e cada revisão tem o próprio status. A ZIP 316, que veremos abaixo, é um bom exemplo: uma revisão está ativa, outra foi retirada e outra ainda é rascunho. Antes de concluir algo, confira o status da revisão de que o texto fala.

## As categorias: que tipo de mudança é

| Categoria | Em inglês | O que muda |
|---|---|---|
| Consenso | *Consensus* | As regras que **todos os nós** seguem. Só vale depois de uma atualização de rede. |
| Padrões | *Standards* | Combinados entre programas, como carteiras, que não mudam as regras da rede. |
| Processo | *Process* | Como as coisas são feitas na Zcash, como o próprio processo das ZIPs. |
| Informativa | *Informational* | Orientações e explicações, que ninguém é obrigado a seguir. |

Com o tempo, você vai notar que os números costumam se agrupar por assunto. Neste guia, por exemplo, aparecem:

- **ZIPs da faixa 200:** as atualizações de rede, como a ZIP 259 (NU7) e a ZIP 280 (NU8);
- **ZIPs da faixa 300:** carteiras e endereços, como as ZIPs 316, 317 e 321, explicadas a seguir;
- **ZIPs da faixa 1000:** o financiamento do desenvolvimento, como as ZIPs 1015, 1016 e 1018.

## ZIP 316: o endereço unificado

**Status:** Revisão 0 ativa, Revisão 1 retirada, Revisão 2 em rascunho (dezembro de 2026).

**O problema.** Até 2020, a Zcash tinha vários tipos de endereço: transparente, Sprout e Sapling, e depois veio a Orchard. Cada tipo tinha o seu formato. Quem ia receber precisava escolher qual mostrar, e quem ia pagar precisava saber se a carteira dele entendia aquele tipo.

**A solução.** A ZIP 316 criou o **endereço unificado**, que começa com **u1**. Ele é como um envelope com vários "destinos" dentro, chamados **receptores**: um da Orchard, um da Sapling e, se quem recebe quiser, um transparente.

- **Quem paga não precisa escolher.** A carteira de quem paga usa o receptor **mais moderno** que ela entende, na ordem: Orchard, Sapling e, por último, transparente.
- **A Ironwood usa o receptor da Orchard.** Segundo a documentação da Ironwood, ela reaproveita as chaves e os receptores da Orchard. Por isso, o seu endereço unificado continua o mesmo, e o pagamento entra na pool nova.
- **O mesmo vale para as chaves de visualização.** A ZIP também define as **chaves de visualização unificadas**, explicadas na página [Chaves de visualização](../trilha-5/13-chaves-de-visualizacao.md).

**As revisões.**

- **Revisão 1 (retirada):** propunha um formato novo de endereço, mas recebeu objeções da comunidade porque ficava difícil perceber o efeito de compartilhar aquele endereço na privacidade.
- **Revisão 2 (rascunho):** propõe dois tipos novos de endereço unificado. Os que começam com **zu** não podem ter receptor transparente, e os que começam com **tu** têm parte transparente e informações extras. A ideia é que você **veja pelo começo** se o endereço pode expor dados na blockchain. Ela também propõe endereços com **data de validade** e os novos começos *uvf* e *uvi* para as chaves de visualização.

A página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md) mostra como reconhecer cada tipo de endereço.

## ZIP 317: a taxa pelo tamanho do envio

**Status:** ativa, com revisões. É uma ZIP de **padrões**: um combinado entre carteiras e quem minera.

**O problema.** Em 2022, todo envio pagava a mesma taxa fixa. Alguns envios com **1.100 saídas** pagavam o mesmo que um envio com 2 saídas. Isso deixava a rede barata demais para quem quisesse sobrecarregá-la.

**A solução.** A taxa passou a depender do número de **partes** do envio (entradas e saídas), e não do valor enviado.

- **Um envio comum paga a taxa mínima**, que cobre duas partes. Desde **19 de novembro de 2026** (ZIP 2009), ela é de **0,00002 ZEC**.
- **Cada parte a mais** acrescenta 0,00001 ZEC.
- **A regra não favorece nenhuma pool:** vale igual para a Ironwood, a Orchard, a Sapling e o lado transparente.

A página [Mineração, taxas e emissão](../aprofundamento/mineracao-taxas-emissao.md) mostra para onde vai a taxa e por que ela foi reduzida.

## ZIP 321: o pedido de pagamento

**Status:** ativa.

**O problema.** Para pagar alguém, era preciso copiar o endereço, digitar o valor e, às vezes, copiar uma mensagem (o **memorando**). Dá trabalho e abre espaço para erros.

**A solução.** A ZIP 321 criou um formato de **pedido de pagamento**: um link ou QR code que começa com **zcash:** e já traz tudo preenchido. Em linguagem simples, um pedido diz: "pague **0,5 ZEC** para **este endereço**, com **esta mensagem**".

- **Quem paga só aprova.** A carteira lê o pedido e monta o envio. A pessoa confere e confirma.
- **Um pedido pode ter vários pagamentos.** Por exemplo, pagar duas pessoas de uma vez, em um único envio.
- **O memorando só vai para endereço blindado.** Se o pedido tentar mandar um memorando para um endereço transparente, a carteira deve recusar o pedido inteiro.

!!! warning "Confira antes de aprovar"
    Um pedido de pagamento é só um texto: qualquer pessoa pode criar um, com qualquer endereço e qualquer valor. Antes de aprovar, confira **quem pediu, o valor e o endereço**, principalmente quando o QR code veio de uma mensagem ou de um site desconhecido. Veja a página [Segurança e golpes](../trilha-3/09-seguranca.md).

## Onde ler as ZIPs

- **Site das ZIPs** (zips.z.cash): todas as ZIPs, com número, título e status na página inicial.
- **Repositório no GitHub:** o texto original e o histórico de cada mudança.
- **Fórum da Comunidade:** onde as ideias são discutidas antes e depois de virar ZIP.

A página [Onde acompanhar a Zcash](../trilha-4/14-onde-acompanhar.md) traz um roteiro curto para ler uma ZIP sem ser da área técnica.

---

## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

- [Índice das ZIPs (site das ZIPs, em inglês)](https://zips.z.cash/): número, título e status de todas as ZIPs.
- [ZIP 0: o processo das ZIPs (site das ZIPs, em inglês)](https://zips.z.cash/zip-0000): para que servem, o caminho de uma proposta, os editores, os status e as categorias.
- [ZIP 316: endereços e chaves de visualização unificados (site das ZIPs, em inglês)](https://zips.z.cash/zip-0316): receptores, ordem de preferência e situação das revisões 0, 1 e 2.
- [Ironwood (documentação, zcash.github.io, em inglês)](https://zcash.github.io/ironwood/print.html): a Ironwood reaproveita as chaves e os receptores da Orchard.
- [ZIP 317: taxas proporcionais (site das ZIPs, em inglês)](https://zips.z.cash/zip-0317): motivo da mudança, cálculo da taxa e regra igual para todas as pools.
- [ZIP 2009: redução da taxa (site das ZIPs, em inglês)](https://zips.z.cash/zip-2009): taxa mínima de 2.000 zatoshis a partir de 19 de novembro de 2026.
- [ZIP 321: pedidos de pagamento (site das ZIPs, em inglês)](https://zips.z.cash/zip-0321): formato do link *zcash:*, vários pagamentos em um envio e regra do memorando.
