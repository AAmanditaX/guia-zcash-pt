---
tipo: atualizável
---

# A carteira em imagens

!!! question "A pergunta desta página"
    Como são as telas de uma carteira de Zcash e o que cada botão faz?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

Esta página é para quem nunca instalou uma carteira. Ela mostra as telas da **Zodl** no iPhone, com a tradução dos botões, porque o aplicativo está em inglês. As explicações completas de cada etapa estão na página [Carteira, passo a passo](../trilha-3/07-carteira.md).

!!! note "Sobre as imagens"
    A Zodl aparece aqui como **exemplo**, não como recomendação. As capturas são de dezembro de 2026, da versão 3.24.0, e as telas podem mudar. Os endereços foram cobertos de propósito. No Android ou em outra carteira, os botões podem estar em outro lugar, mas a ideia é a mesma. Para comparar as opções, veja [Algumas carteiras para conhecer](../trilha-3/07-carteira.md#algumas-carteiras-para-conhecer).

## 1. Encontre a carteira na loja

![Página da Zodl na App Store, com o ícone, o nome Zodl: Zcash Wallet e o botão Abrir](../assets/telas/zodl-loja.webp){ width="300" loading=lazy }

Confira o nome e o ícone. Se você ainda não tem o aplicativo, o botão mostra **Obter**. Na imagem, ele mostra **Abrir** porque a carteira já estava instalada.

Depois, role a página até encontrar o **desenvolvedor**, que é quem publica o aplicativo:

![Parte da página da loja em que o desenvolvedor aparece como The Zerocoin Electric Coin Company](../assets/telas/zodl-desenvolvedor.webp){ width="300" loading=lazy }

??? question "Por que o desenvolvedor não se chama Zodl?"
    A loja mostra **The Zerocoin Electric Coin Company**, o nome da antiga **ECC**. A Zodl é o novo nome da **Zashi**, carteira desenvolvida pela ECC. A mudança aconteceu no início de 2026, quando a **Zcash Open Development Lab (ZODL)** passou a cuidar da carteira e a ECC deixou de existir. A história completa está em [Quem cuida da Zcash](../trilha-4/11-quem-cuida-da-zcash.md#e-a-ecc).

    O nome do desenvolvedor pode mudar no futuro. Na dúvida, chegue à loja pelo link do site oficial da carteira.

## 2. Crie uma carteira nova

![Tela de boas-vindas da Zodl, com os botões Restore Existing Wallet e Create New Wallet](../assets/telas/zodl-boas-vindas.webp){ width="300" loading=lazy }

| Botão | O que significa | Quando usar |
|---|---|---|
| ***Create New Wallet*** | Criar uma carteira nova | É a sua primeira vez |
| ***Restore Existing Wallet*** | Restaurar uma carteira que já existe | Você já tem uma frase-semente (*seed phrase*) e quer recuperar a carteira |

## 3. Guarde a frase-semente (*seed phrase*) {#3-guarde-a-frase-semente}

A Zodl cria a sua frase-semente (*seed phrase*) **sem mostrá-la na hora**. Segundo a ajuda oficial, ela só pede para você guardar a frase **depois do primeiro recebimento**.

!!! warning "Não espere o aviso"
    Guarde a frase-semente (*seed phrase*) **antes** de receber qualquer valor. Se você perder o celular sem ter a frase, ninguém consegue recuperar o seu dinheiro, nem a equipe da Zodl.

Para ver a frase, toque nos três pontinhos, no alto da tela inicial, e siga este caminho: ***Advanced Settings*** (configurações avançadas) e depois ***Secret Recovery Phrase*** (frase secreta de recuperação). *Recovery phrase* é outro nome em inglês para a frase-semente (*seed phrase*).

![Tela Advanced Settings da Zodl, com a opção Secret Recovery Phrase no alto da lista e o botão vermelho Reset Zodl embaixo](../assets/telas/zodl-configuracoes.webp){ width="300" loading=lazy }

Antes de tocar nessa opção, veja se ninguém está olhando a sua tela e tenha papel e caneta à mão.

<figure style="margin:1.5em 0;width:100%">
--8<-- "frase-semente.svg"
</figure>

Anote também a **data de nascimento** da carteira (*Wallet Birthday Height*), que ajuda a restaurá-la mais rápido.

Não há captura da tela seguinte, e isso é proposital: **a frase-semente (*seed phrase*) nunca deve aparecer em uma imagem**.

## 4. Conheça a tela inicial

![Tela inicial da Zodl com saldo zero e os botões Receive, Send, Pay e Swap](../assets/telas/zodl-inicio.webp){ width="300" loading=lazy }

O número grande é o seu **saldo em ZEC**. Abaixo dele ficam quatro botões:

| Botão | Tradução | Para que serve |
|---|---|---|
| ***Receive*** | Receber | Mostrar o seu endereço |
| ***Send*** | Enviar | Mandar ZEC para outra pessoa |
| ***Pay*** | Pagar | Pagar com ZEC quem recebe em outra moeda |
| ***Swap*** | Trocar | Converter ZEC em outra moeda, ou outra moeda em ZEC |

No alto, o **olho** esconde os valores, o que ajuda quando há alguém por perto. Os **três pontinhos** abrem o menu. A frase *There's nothing here, yet* quer dizer "ainda não há nada aqui": é onde vai aparecer o seu histórico.

### Para ver o saldo em reais

![Tela Currency Conversion da Zodl, com a moeda BRL, Brazilian Real, selecionada](../assets/telas/zodl-conversao.webp){ width="300" loading=lazy }

A faixa roxa oferece a **conversão de moeda** (*Currency Conversion*). Em *Select currency*, escolha **BRL Brazilian Real** (real brasileiro) e toque em ***Enable*** (ativar). Se não quiser agora, toque em ***Skip for Now*** (pular por enquanto).

- O valor em reais é só uma **referência**. O seu saldo continua em ZEC.
- Em *Swap* e *Pay*, os valores continuam em **dólar**, como avisa a própria tela.
- Para buscar a cotação, o aplicativo consulta um serviço externo. A ajuda da Zodl recomenda ligar a proteção da **Tor** ou usar uma VPN, para que esse serviço não veja o seu endereço de internet (IP).

## 5. Espere a sincronização

![Tela inicial da Zodl com a faixa Syncing, 0.0% Complete, Your wallet is updating](../assets/telas/zodl-sincronizacao.webp){ width="300" loading=lazy }

A faixa ***Syncing*** (sincronizando) mostra que a carteira está se atualizando com a blockchain. *Your wallet is updating* quer dizer "sua carteira está sendo atualizada".

Se você ficou muito tempo sem abrir o aplicativo, isso pode demorar. Deixe-o aberto, de preferência no Wi-Fi. O motivo da espera está em [Por que a carteira demora para sincronizar?](../aprofundamento/perguntas-tecnicas.md#por-que-a-carteira-demora-para-sincronizar)

## 6. Receba ZEC

Na tela inicial, toque em ***Receive***.

![Tela Receive ZEC da Zodl, com três tipos de endereço e os botões Copy, QR Code e Request](../assets/telas/zodl-receber.webp){ width="300" loading=lazy }

A carteira mostra três endereços:

| Na tela | O que é | Quando usar |
|---|---|---|
| ***Zcash Shielded Address*** | Endereço **blindado** | Sempre que puder. É a opção com privacidade. |
| ***Zcash Transparent Address*** | Endereço **transparente** | Quando quem envia, como algumas corretoras, não aceita o blindado |
| ***Zcash PQ Transparent Address*** | Endereço transparente **pós-quântico** | Em casos específicos. Também é público, e muitas corretoras e carteiras ainda não enviam para ele. |

Para passar o endereço a alguém, use um destes botões:

- ***Copy***: copia o endereço, para você colar em uma mensagem.
- ***QR Code***: mostra um código para a outra pessoa ler com a câmera.
- ***Request***: cria um pedido de pagamento, já com o valor.

É normal o endereço blindado **mudar** cada vez que você abre essa tela. Todos levam à mesma carteira.

## 7. Envie ZEC

Na tela inicial, toque em ***Send***.

![Tela Send da Zodl preenchida com o valor 0,0001 e a mensagem Traga pão](../assets/telas/zodl-enviar.webp){ width="300" loading=lazy }

1. ***Send to*** (enviar para): cole o endereço de quem vai receber ou toque no ícone de QR code para ler o código.
2. ***Amount*** (valor): digite a quantia em ZEC, à esquerda, ou em dinheiro comum, à direita.
3. ***Message*** (mensagem): escreva um recado, se quiser. É o **memorando**, que só pode acompanhar envios para um endereço blindado. No exemplo: "Traga pão."
4. ***Review*** (revisar): abre a conferência antes do envio.

!!! tip "O botão *Review* está apagado?"
    Olhe a linha ***Spendable*** (disponível para gastar), logo abaixo do saldo. Se houver um círculo girando, como na imagem, a carteira ainda está calculando quanto pode ser gasto. **Espere terminar.** Se o círculo não parar, feche o aplicativo e abra de novo.

    Confira também o endereço e o valor. *Invalid address* é endereço inválido, *Invalid amount* é valor inválido e *Insufficient funds* é saldo insuficiente.

### Confira a taxa e confirme

Depois de ***Review***, a carteira mostra a tela ***Confirmation*** (confirmação), com o resumo do envio:

![Tela Confirmation da Zodl, com total de 0,00012 ZEC, valor de 0,0001 e taxa de 0,00002](../assets/telas/zodl-confirmacao.webp){ width="300" loading=lazy }

| Na tela | O que é | No exemplo |
|---|---|---|
| ***Total Amount*** | Total que sai da sua carteira | 0,00012 ZEC |
| ***Send to*** | Endereço de quem vai receber, agora por inteiro | Coberto na imagem |
| ***Amount*** | Valor que a pessoa recebe | 0,0001 ZEC |
| ***Fee*** | **Taxa** da rede | 0,00002 ZEC |
| ***Message*** | O seu memorando | "Traga pão" |

!!! tip "Os números pequenos também contam"
    A Zodl mostra as últimas casas em tamanho menor. O **0,000** seguido de um **02** pequeno é **0,00002**.

A taxa não depende do valor enviado, e sim do tamanho do envio. Para saber para onde ela vai, veja [Mineração, taxas e emissão](../aprofundamento/mineracao-taxas-emissao.md).

Confira tudo com calma, principalmente o endereço. Se algo estiver errado, toque na seta no alto da tela para voltar. Ao tocar em ***Send***, o envio acontece, e **um envio confirmado não pode ser desfeito**.

Na primeira vez, faça um teste com um valor bem pequeno.

## 8. Conheça o menu

![Menu More da Zodl, com as opções da agenda de endereços até o envio de comentários](../assets/telas/zodl-menu.webp){ width="300" loading=lazy }

Os três pontinhos da tela inicial abrem o menu ***More*** (mais):

| Na tela | O que é |
|---|---|
| ***Address Book*** | Agenda, para salvar endereços que você usa sempre |
| ***Currency Conversion*** | Conversão de moeda, para ver o saldo em reais |
| ***Beta: Coinholder Polling*** | Votações de quem tem ZEC, em fase de testes. Veja [Como a Zcash decide](../trilha-6/15-governanca-e-votacoes.md). |
| ***Advanced Settings*** | Configurações avançadas, onde fica a frase-semente (*seed phrase*) |
| ***What's New*** | Novidades da versão |
| ***About*** | Sobre o aplicativo |
| ***Send Us Feedback*** | Enviar comentários para a equipe |

### As configurações avançadas

São as opções da tela ***Advanced Settings***, que apareceu na etapa 3:

| Na tela | O que é |
|---|---|
| ***Secret Recovery Phrase*** | A sua frase-semente (*seed phrase*) |
| ***Export Private Data*** | Exportar dados privados. O arquivo revela o seu saldo e o seu histórico: não envie a ninguém. |
| ***Export Viewing Key*** | Exportar a chave de visualização, que deixa outra pessoa ver os seus pagamentos, sem poder gastar. Veja a tela em [Chaves de visualização](../trilha-5/13-chaves-de-visualizacao.md#um-exemplo-a-tela-da-zodl). |
| ***Export Tax File*** | Exportar uma planilha com os envios e recebimentos do ano anterior, útil para a contabilidade. Ela também revela o seu histórico. |
| ***Choose a Server*** | Escolher o servidor que entrega os dados da rede à carteira. Quem está começando pode deixar como está. |
| ***Tor Protection*** | Proteção da **Tor**, que esconde o seu endereço de internet (IP) |

!!! danger "Cuidado com *Reset Zodl*"
    O botão vermelho, no fim dessa tela, serve para **redefinir** a carteira. Não use essa opção nem apague o aplicativo sem ter a frase-semente (*seed phrase*) guardada. Sem ela, você perde o acesso ao seu ZEC.

## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

- Capturas de tela da Zodl 3.24.0 e da App Store brasileira, feitas por Amanda Camargo em dezembro de 2026.
- [Como criar a sua carteira (suporte da Zodl, em inglês)](https://support.zodl.com/article/23-creating-your-zodl-wallet): criação da carteira e aviso de backup depois do primeiro recebimento.
- [Como exportar dados privados (suporte da Zodl, em inglês)](https://support.zodl.com/article/67-exporting-and-viewing-private-data): o que o arquivo contém.
- [Como exportar o arquivo para impostos (suporte da Zodl, em inglês)](https://support.zodl.com/article/22-exporting-a-tax-file): para que serve o arquivo.
- [Como guardar a frase de recuperação (suporte da Zodl, em inglês)](https://support.zodl.com/article/12-backing-up-zodl): as 24 palavras, onde encontrá-las, como guardá-las e o que acontece ao redefinir a carteira.
- [Como ativar a conversão de moeda (suporte da Zodl, em inglês)](https://support.zodl.com/article/27-enabling-currency-conversion): de onde vem a cotação e como proteger o IP.
- [Por que o meu endereço muda? (suporte da Zodl, em inglês)](https://support.zodl.com/article/71-why-does-receiving-address-change): endereços blindados novos a cada uso.
- [Como mover fundos para um endereço transparente pós-quântico (suporte da Zodl, em inglês)](https://support.zodl.com/article/72-moving-funds-to-a-post-quantum-pq-transparent-address): o que fica público e o suporte ainda limitado.
- [Quando o saldo pode ser gasto (suporte da Zodl, em inglês)](https://support.zodl.com/article/35-when-are-funds-spendable): a linha *Spendable*.
- [Zodl para iPhone (GitHub, em inglês)](https://github.com/zodl-inc/zodl-ios): textos dos botões e condições que liberam o *Review*.
- [Comunicado do conselho da Bootstrap (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/a-message-from-the-bootstrap-board/54329?page=2): transferência da tecnologia da Zashi e encerramento da ECC, em fevereiro de 2026.
