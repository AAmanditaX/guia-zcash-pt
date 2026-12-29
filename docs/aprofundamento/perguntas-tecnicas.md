---
tipo: atualizável
---

# Perguntas técnicas explicadas

!!! question "A pergunta desta página"
    Por que a carteira e a rede se comportam desse jeito?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

Esta página responde a dúvidas que costumam aparecer **depois** dos primeiros envios. Se você está começando, veja antes a página [Mitos e perguntas frequentes](../trilha-3/08-mitos-e-faq.md).

Cada resposta começa com um resumo em negrito. Se ele bastar, pode pular para a próxima.

## Saldo e envios

### Por que parte do meu saldo fica pendente depois de um envio?

**Porque a carteira está esperando o seu troco ser confirmado.**

O saldo da carteira funciona como **cédulas**, e não como uma conta corrente. Imagine que você tem uma nota de R$ 50 e paga algo de R$ 10. Você entrega a nota inteira e recebe R$ 40 de troco.

Com o ZEC é parecido. Se você recebeu 5 ZEC de uma vez e envia 1 ZEC, a carteira usa a "cédula" de 5 inteira e cria outra, de quase 4 ZEC, que volta para você. Esse troco precisa entrar em um bloco e receber algumas **confirmações** antes de ser usado de novo.

A recomendação da ZIP 315, ainda em rascunho, é esperar:

| O que chegou | Confirmações | Tempo aproximado, com um bloco a cada 25 segundos |
|---|---|---|
| Troco de um envio seu | 3 | Pouco mais de 1 minuto |
| Pagamento de outra pessoa | 10 | Cerca de 4 minutos |

A Zodl informa usar esses mesmos números. Outras carteiras podem usar outros.

### Posso cancelar um envio?

**Não. Depois que o envio entra em um bloco, não há como desfazê-lo.**

Não existe um botão de estorno nem uma central que possa devolver o valor. Só quem recebeu pode enviar o ZEC de volta.

Há um caso diferente: o envio que **não chega a entrar** em um bloco. Ele expira em cerca de 50 minutos, e o dinheiro continua na sua carteira. A página [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md) mostra esse caminho.

Por isso, confira o endereço antes de enviar e, em valores maiores, faça antes um teste com uma quantia pequena.

### Por que a carteira demora para sincronizar?

**Porque ela procura os seus pagamentos sozinha, para não contar a ninguém quais são seus.**

Imagine uma parede com milhares de caixas de correio trancadas, todas iguais. Para achar a sua correspondência sem perguntar a ninguém, você testa a sua chave em cada uma. A carteira faz isso com os envios blindados: baixa um resumo dos blocos e testa a sua chave em cada envio. Se o servidor fizesse essa busca, ele saberia quais pagamentos são seus.

Quanto mais blocos houver para testar, maior a demora. É por isso que restaurar uma carteira antiga leva mais tempo do que abrir uma nova.

!!! tip "Anote a data de nascimento da carteira"
    A **data de nascimento** (em inglês, *birthday height*) é o número do último bloco que existia quando a carteira foi criada. Com ela, a carteira pula tudo o que veio antes e sincroniza mais rápido. Na Zodl, ela aparece na tela em que você guarda a frase-semente (*seed phrase*). Se você não a anotou, a Zodl permite informar o mês e o ano aproximados. Na dúvida, escolha uma data **mais antiga**: uma data recente demais pode esconder pagamentos que chegaram antes dela.

## Endereços e carteiras

### Por que o meu endereço blindado muda?

**Para proteger você. Os endereços antigos continuam funcionando.**

Algumas carteiras, como a Zodl, mostram um endereço blindado novo cada vez que você abre a tela de receber. Todos levam à mesma carteira.

É como ter várias caixas postais que entregam na mesma casa. Se você der o mesmo endereço a duas lojas, elas podem comparar os cadastros e descobrir que se trata da mesma pessoa. Com endereços diferentes, essa comparação não funciona.

Usar muitos endereços também não deixa a carteira mais lenta, porque a mesma chave encontra os pagamentos de todos eles.

### Posso usar a mesma frase-semente (*seed phrase*) em outra carteira? {#posso-usar-a-mesma-frase-semente-em-outra-carteira}

**Muitas vezes, sim, mas o saldo pode não aparecer por inteiro.**

As carteiras de Zcash seguem um padrão comum, a **ZIP 32**, que define como as chaves nascem da frase-semente (*seed phrase*). Por isso, uma carteira costuma reconhecer a frase criada em outra. Mesmo assim, o saldo pode aparecer incompleto por alguns motivos:

- a carteira nova não trabalha com a pool em que o seu ZEC está;
- a data de nascimento informada é recente demais;
- o dinheiro está em uma segunda conta, que a carteira nova não procurou.

Se isso acontecer, o ZEC não sumiu: ele está registrado na blockchain, e a carteira original continua a mostrá-lo.

!!! warning "Antes de digitar a frase em outro lugar"
    Cada aplicativo que recebe a sua frase-semente (*seed phrase*) passa a ter acesso ao seu dinheiro. Baixe apenas pelo site oficial da carteira e nunca digite a frase em um site ou em uma conversa de suporte. Se a frase é de uma **carteira de hardware**, não a digite no celular: isso anula a proteção do aparelho. A página [Segurança e golpes](../trilha-3/09-seguranca.md) traz outros cuidados.

### Por que a corretora não aceita o meu endereço blindado?

**Porque muitas corretoras só trabalham com endereços transparentes.**

Quando a corretora mostra "endereço inválido" para um endereço que começa com *u1*, ela provavelmente só envia para endereços que começam com *t*. Nesse caso, use o endereço **transparente** da sua carteira e, quando o ZEC chegar, **blinde** o saldo. O caminho está na página [Como obter ZEC](../trilha-3/10-como-obter-zec.md).

No sentido contrário, ao depositar, você pode encontrar um endereço que começa com ***tex***. Ele foi criado para corretoras que precisam ver de qual endereço o dinheiro veio e aceita apenas ZEC **transparente**. As carteiras compatíveis cuidam disso: passam o valor por um endereço transparente temporário antes de enviá-lo.

## Segurança da rede

### Se os valores são secretos, como saber que ninguém criou ZEC a mais?

**A rede não vê cada valor, mas confere a prova de cada envio e o total de cada pool.**

São duas proteções:

1. **A prova de cada envio.** Ela garante que o valor que sai é igual ao que entra, sem mostrar quanto é. A página [Como a privacidade funciona](../trilha-2/06-como-funciona.md) explica.
2. **O total de cada pool.** Tudo o que entra em uma pool ou sai dela é público. Se um bloco fizesse sair mais do que entrou, ou se o total passasse de 21 milhões de ZEC, todos os nós teriam de recusá-lo. É a **catraca**, da página [Pools: onde o dinheiro fica](../trilha-5/12-pools.md).

**A catraca tem um limite.** Ela não enxerga o que acontece dentro da pool. Se a prova tivesse uma falha, a catraca impediria que saísse mais do que entrou, mas não mostraria o problema na hora. Por isso, as provas passam por auditorias, e a Ironwood teve também uma verificação formal, que confere o desenho com métodos matemáticos.

### Um computador quântico poderia revelar os meus envios antigos?

**Hoje, não se conhece um computador capaz disso. No futuro, o risco depende de quem conhece o seu endereço.**

A blockchain guarda tudo para sempre. Alguém poderia copiar os dados hoje e tentar abri-los no futuro, com uma máquina mais potente. Em inglês, essa ideia se chama *harvest now, decrypt later* ("colher agora, decifrar depois").

- **O que ajuda.** O endereço blindado **não aparece** na blockchain. Segundo a equipe da ZODL, isso dá uma proteção extra, mesmo contra computadores quânticos, quando quem ataca **não conhece** o seu endereço.
- **O que ainda falta.** Os envios blindados ainda não usam criptografia pós-quântica. Ela está entre as próximas etapas anunciadas, sem data definida.
- **O que você pode fazer.** Evite publicar o seu endereço blindado e use endereços diferentes para pessoas e serviços diferentes.

!!! info "E o meu dinheiro?"
    Essa é outra pergunta: uma coisa é **ler** os envios, outra é **gastar** o saldo. A Ironwood foi desenhada para permitir **recuperar** os fundos se um dia essa ameaça se tornar real. Isso não vale para as pools antigas. Já os endereços transparentes pós-quânticos, da NU8, protegem o saldo, mas são **públicos**. A Zodl explica que o saldo que já está na Ironwood não precisa ser movido.

## Ficou com outra dúvida?

- Para um termo desconhecido, veja o [Glossário](../glossario.md).
- Para conversar com a comunidade em português, veja a página [Participar da comunidade](../trilha-6/16-participar-da-comunidade.md).

## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

- [ZIP 315: boas práticas para carteiras (rascunho, em inglês)](https://zips.z.cash/zip-0315): confirmações recomendadas para o troco e para os pagamentos recebidos.
- [Quando o saldo pode ser gasto (suporte da Zodl, em inglês)](https://support.zodl.com/article/35-when-are-funds-spendable): 10 confirmações para o que chega e 3 para o troco. O texto é de abril de 2026, por isso os minutos citados nele ainda usam o intervalo antigo entre blocos.
- [ZIP 218: blocos a cada 25 segundos (em inglês)](https://zips.z.cash/zip-0218): intervalo atual entre os blocos.
- [ZIP 203: expiração de transações (em inglês)](https://zips.z.cash/zip-0203): o que acontece com um envio que não entra em um bloco.
- [ZIP 307: protocolo para carteiras leves (em inglês)](https://zips.z.cash/zip-0307): como a carteira testa a própria chave em cada envio.
- [Como recuperar a carteira (suporte da Zodl, em inglês)](https://support.zodl.com/article/13-recovering-your-zodl-wallet): frase-semente (*seed phrase*) e data de nascimento da carteira.
- [Por que o meu endereço muda? (suporte da Zodl, em inglês)](https://support.zodl.com/article/71-why-does-receiving-address-change): endereços novos a cada uso e validade dos antigos.
- [ZIP 32: como as chaves nascem da frase-semente (*seed phrase*), em inglês](https://zips.z.cash/zip-0032): padrão comum entre carteiras, contas e endereços que não podem ser ligados entre si.
- [Como conectar uma carteira Keystone (suporte da Zodl, em inglês)](https://support.zodl.com/article/33-connecting-a-keystone-wallet): por que não repetir a frase-semente (*seed phrase*) entre a carteira de hardware e a do celular.
- [Como receber de uma corretora (suporte da Zodl, em inglês)](https://support.zodl.com/article/25-depositing-from-exchanges): a mensagem "endereço inválido" e o uso do endereço transparente.
- [ZIP 320: endereços que só aceitam ZEC transparente (em inglês)](https://zips.z.cash/zip-0320): os endereços que começam com *tex*.
- [ZIP 209: proibição de saldo negativo nas pools (em inglês)](https://zips.z.cash/zip-0209): a regra da catraca e o limite total de ZEC.
- [ZIP 2005: recuperação dos fundos da Ironwood (em inglês)](https://zips.z.cash/zip-2005): o que a Ironwood permite recuperar e o que ela ainda não protege.
- [A transição da Zcash para a segurança pós-quântica (Zodl, em inglês)](https://zodl.com/zcashs-transition-to-post-quantum-security/): etapas previstas e a proteção de quem não divulga o endereço blindado.
- [Como mover fundos para um endereço transparente pós-quântico (suporte da Zodl, em inglês)](https://support.zodl.com/article/72-moving-funds-to-a-post-quantum-pq-transparent-address): o que fica público e por que o saldo da Ironwood não precisa ser movido.
