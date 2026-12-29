---
tipo: atualizável
---

# Mitos e perguntas frequentes

!!! question "A pergunta desta página"
    Quais são as dúvidas mais comuns sobre a Zcash, e o que há de verdade em cada uma?

*Tempo de leitura: 7 minutos · Última revisão: dezembro de 2026*

## A Zcash é anônima?

A palavra mais precisa é **privada**. Nas transações entre endereços blindados, quem enviou, quem recebeu e o valor ficam protegidos por criptografia. Mas existem limites que vale conhecer:

- O **fato** de que a transação aconteceu e a **taxa** continuam visíveis. Por isso, o melhor é deixar que a carteira escolha a taxa por você: um valor diferente do comum chama atenção.
- A privacidade pode ser reduzida quando há **ligação com transações transparentes**, como vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md).
- A criptografia da blockchain **não esconde o seu endereço de internet (IP)**. O IP é como o endereço do remetente em um envelope: mesmo sem ler a carta, quem observa a rede pode perceber que vários envios saíram do mesmo lugar. Para esconder esse endereço, existem redes como a **Tor** e a **Nym**, que fazem a conexão passar por vários computadores no caminho. Várias carteiras já oferecem essa proteção, como mostra a página [Carteira, passo a passo](07-carteira.md).
- O que você mesmo **divulga** (como o seu endereço) não é protegido por ninguém.

Em resumo: a Zcash oferece **privacidade forte para o que está na blockchain**, e a privacidade completa depende também de como cada pessoa a utiliza.

## A privacidade é só para quem tem algo a esconder?

Não. Como vimos na [primeira página](../trilha-1/01-por-que-privacidade.md), **privacidade não é segredo**. Fechar a porta do banheiro ou a cortina de casa não significa ter algo a esconder: significa decidir quem pode ver o quê. Privacidade é poder escolher o que compartilhar, e com quem. A mesma lógica vale para o dinheiro, cujo histórico revela onde moramos, o que consumimos e com quem nos relacionamos.

## Preciso usar a privacidade o tempo todo?

Não. A privacidade na Zcash é uma **escolha**: o endereço transparente deixa a transação visível, como no Bitcoin, e o blindado protege os detalhes. Algumas carteiras, como a Zodl, pedem que você passe o saldo transparente para o lado blindado antes de gastá-lo. Guardar o saldo do lado blindado também é o que recomenda uma proposta de boas práticas para carteiras. O endereço transparente continua útil com serviços que ainda não aceitam o blindado.

## A Zcash é uma cópia do Bitcoin?

Ela tem uma relação de parentesco: foi construída em 2016 a partir do código do Bitcoin, que é aberto, e tem o mesmo limite de **21 milhões de moedas**. Mas acrescenta o que o Bitcoin não tem: a tecnologia de **provas de conhecimento zero** (os zk-SNARKs), que permite transações com os detalhes protegidos. Foi o que vimos na página [O que é a Zcash e de onde veio](../trilha-2/04-o-que-e-zcash.md) e na página [Como a privacidade funciona](../trilha-2/06-como-funciona.md).

## Dá para mostrar uma transação privada a alguém, se eu quiser?

Dá. Quem tem uma carteira blindada pode usar uma **chave de visualização** (há dois tipos, de entrada e completa, como vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md)) para permitir que outra pessoa **veja** determinadas transações, **sem poder gastar o dinheiro**. A privacidade, portanto, não impede a transparência quando você a escolhe. Você decide quem vê o quê. Veja os cuidados na página [Chaves de visualização](../trilha-5/13-chaves-de-visualizacao.md).

## E se eu perder a minha frase-semente (*seed phrase*)? {#e-se-eu-perder-a-minha-frase-semente}

Não há como recuperá-la. Não existe uma central, um suporte ou uma empresa que possa fazer isso por você. O suporte da Zodl, por exemplo, avisa que não tem acesso à frase de ninguém e que, sem ela, o saldo não pode ser recuperado. Ele também avisa que a equipe **nunca pede** essa frase: quem pede está tentando aplicar um golpe.

É o preço da autonomia: o controle é seu, e o cuidado também. Por isso, o guia dedica uma página inteira a esse tema, a página [Segurança e golpes](09-seguranca.md).

## Quem controla a Zcash?

Ninguém sozinho. É um projeto de **código aberto**, mantido por diferentes organizações e pela comunidade. Qualquer mudança começa como uma proposta escrita e pública, chamada **ZIP**, e só passa a valer quando a maior parte da rede instala a atualização. Quem faz o quê, quem financia e como as decisões são tomadas está na página [Quem cuida da Zcash](../trilha-4/11-quem-cuida-da-zcash.md).

## Preciso saber programação para usar a Zcash?

Não. Uma carteira como as que vimos na página [Carteira, passo a passo](07-carteira.md) funciona como um aplicativo comum, e é possível aprender a usá-la sem conhecimento técnico.

## Como se obtém ZEC?

Existem diferentes caminhos, e eles variam conforme o lugar e o momento: pela corretora ou pela troca dentro da própria carteira. Veja o passo a passo na página [Como obter ZEC](10-como-obter-zec.md).

## É permitido usar a Zcash?

As regras sobre criptoativos variam de lugar para lugar e mudam com o tempo. Este guia é educativo e não oferece aconselhamento jurídico. Em caso de dúvida, consulte as fontes oficiais ou um profissional. Veja o aviso completo em [Sobre este guia](../sobre.md).

!!! tip "Quer ir além?"
    A página [Perguntas técnicas explicadas](../aprofundamento/perguntas-tecnicas.md) responde a dúvidas como "por que parte do meu saldo fica pendente?" e "por que o meu endereço muda?".


## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

- [Noções básicas da Zcash (documentação da Zcash, em inglês)](https://zcash.readthedocs.io/en/latest/rtd_pages/basics.html): privacidade opcional, o que continua visível em uma transação blindada e chave de visualização.
- [Recomendações de privacidade (documentação da Zcash, em inglês)](https://zcash.readthedocs.io/en/latest/rtd_pages/privacy_recommendations_best_practices.html): a taxa é pública e a rede não esconde o endereço IP.
- [Como ativar a proteção da Tor (suporte da Zodl, em inglês)](https://support.zodl.com/article/17-enabling-tor-protection): uso da rede Tor para proteger o endereço IP.
- [Por que a privacidade é tão importante? (z.cash, em inglês)](https://z.cash/learn/why-is-privacy-so-important/): privacidade como poder de escolher o que compartilhar e com quem.
- [Como blindar ZEC transparente (suporte da Zodl, em inglês)](https://support.zodl.com/article/36-shielding-transparent-zec): a carteira pede que o saldo seja blindado antes de ser gasto.
- [ZIP 315: boas práticas para carteiras (zips.z.cash, em inglês)](https://zips.z.cash/zip-0315): proposta que recomenda guardar o saldo do lado blindado.
- [A Zcash tem um limite de moedas? (z.cash, em inglês)](https://z.cash/learn/does-zcash-have-a-max-supply/): origem no código do Bitcoin e limite de 21 milhões de moedas.
- [Qual é a diferença entre a Zcash e o Bitcoin? (z.cash, em inglês)](https://z.cash/learn/how-is-zcash-different-than-bitcoin/): criação em 2016 e acréscimo das provas de conhecimento zero.
- [Como guardar a frase de recuperação (suporte da Zodl, em inglês)](https://support.zodl.com/article/12-backing-up-zodl): sem a frase, não há como recuperar o saldo, e a equipe nunca a pede.
- [Informações da rede (z.cash, em inglês)](https://z.cash/network/): rede descentralizada, processo das ZIPs e participação da comunidade.
