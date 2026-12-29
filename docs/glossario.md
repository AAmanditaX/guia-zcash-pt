---
tipo: estável
---

# Glossário

Termos explicados em linguagem simples. A lista cresce junto com o guia.

*Última revisão: dezembro de 2026*

## Conceitos gerais

Blockchain
:   Um livro de registros compartilhado, mantido por muitos computadores ao mesmo tempo, em que as transações ficam gravadas em sequência e é muito difícil alterar o que já foi escrito.

Criptomoeda
:   Dinheiro digital que funciona sobre uma blockchain, sem depender de uma instituição central para registrar quem tem o quê.

Zcash (ZEC)
:   Criptomoeda lançada em 2016 que permite fazer transações com privacidade. ZEC é o símbolo da moeda, usado no masculino: o ZEC.

Carteira
:   Aplicativo ou dispositivo que guarda as suas chaves e permite enviar e receber criptomoedas. Na prática, quem controla as chaves controla o dinheiro.

Frase-semente (*seed phrase*)
:   Sequência de palavras que funciona como a "chave-mestra" da sua carteira. Quem tem essa frase tem acesso aos seus fundos. Nunca deve ser compartilhada.

Nó (*node*)
:   Computador que participa da rede e confere as transações. Um **nó completo** guarda e confere toda a blockchain, sem depender de outra pessoa.

## Endereços e transações

Mempool (fila de espera)
:   Lista de envios que já foram conferidos por um nó e aguardam a vez de entrar em um bloco.

Confirmação
:   Cada bloco novo registrado depois do bloco de um envio. Quanto mais confirmações, mais difícil é desfazer o registro.

Troco
:   Parte do valor que volta para a sua própria carteira depois de um envio, como o troco de uma cédula. Só pode ser usado de novo depois de algumas confirmações.

Saldo disponível (*spendable*)
:   Parte do saldo que já pode ser gasta. O restante ainda espera confirmações ou precisa ser blindado antes. Veja a página [A carteira em imagens](referencia/carteira-em-imagens.md).

Data de nascimento da carteira (*birthday height*)
:   Número do último bloco que existia quando a carteira foi criada. Ao restaurar a carteira, ele evita a busca nos blocos anteriores e deixa a sincronização mais rápida.

Sincronização
:   Etapa em que a carteira baixa um resumo dos blocos e procura, com a sua chave, os pagamentos que são seus.

Expiração
:   Prazo para um envio entrar em um bloco. Se o prazo passa, o envio sai da fila, e o dinheiro continua na carteira de quem enviou.

Mineração
:   Trabalho de resolver um quebra-cabeça matemático para registrar um bloco novo. Quem resolve primeiro recebe a recompensa de bloco. Veja a página [Tecnologia explicada](trilha-6/18-tecnologia-explicada.md).

Prova de trabalho (*proof of work*)
:   Método usado pela Zcash para decidir quem registra o próximo bloco: ganha quem resolve primeiro o quebra-cabeça. Na Zcash, ele se chama Equihash.

ASIC
:   Máquina feita para uma única tarefa. Na Zcash, são os computadores usados para minerar.

Dificuldade
:   Medida de quão difícil está o quebra-cabeça da mineração. Ela se ajusta sozinha para manter o ritmo médio dos blocos.

Servidor de dados (lightwalletd, Zaino)
:   Programa que entrega às carteiras de celular os dados da blockchain e repassa os envios para um nó. Não lê o conteúdo de um envio blindado, mas vê o endereço IP de quem se conecta.

Explorador de blocos
:   Site que mostra o que está registrado na blockchain, como blocos e transações. Nas transações blindadas, não mostra quem enviou, quem recebeu nem o valor. Veja a página [Carteiras, ferramentas e projetos](ecossistema/carteiras-ferramentas-projetos.md).

Indexador
:   Programa que organiza os dados da blockchain para que carteiras e exploradores encontrem rápido o que precisam. O Zaino é um exemplo.

Zebra
:   O principal programa de nó da Zcash, mantido pela Zcash Foundation.

Zakura
:   Programa de nó da Zcash feito a partir do Zebra, com foco em velocidade e em ocupar menos espaço. É mantido pelo Valar Group e pelo Project Tachyon.

Zallet
:   Carteira que funciona junto com um nó completo, criada para substituir a carteira do programa antigo, o zcashd. Está em fase de testes (beta).

Endereço transparente
:   Tipo de endereço da Zcash cujas transações ficam visíveis publicamente, como no Bitcoin. Em geral começa com a letra *t*.

Endereço blindado
:   Tipo de endereço da Zcash que protege os detalhes da transação, como quem enviou, quem recebeu e o valor.

Endereço unificado
:   Um único endereço que reúne os diferentes tipos de endereço da Zcash, para que a pessoa compartilhe apenas um e a carteira escolha o melhor caminho. Começa com *u1*.

Blindar
:   Passar valores do lado transparente para o lado blindado. Nessa passagem, o valor e o endereço transparente de quem envia ficam visíveis.

Desblindar
:   Passar valores do lado blindado para o lado transparente. Nessa passagem, o valor e o endereço transparente de quem recebe ficam visíveis.

Taxa
:   Pequeno valor em ZEC pago para que uma transação seja processada. A taxa é pública mesmo nas transações blindadas. Por isso, o melhor é deixar que a carteira escolha o valor. Veja a página [Mineração, taxas e emissão](aprofundamento/mineracao-taxas-emissao.md).

Endereço TEX
:   Endereço que começa com *tex* e aceita apenas ZEC transparente. Foi criado para corretoras que precisam ver de qual endereço o dinheiro veio. Definido na ZIP 320.

Receptor (*receiver*)
:   Cada "destino" guardado dentro de um endereço unificado: um da Orchard, um da Sapling e, se quem recebe quiser, um transparente. A carteira de quem paga usa o mais moderno que entende. Definido na ZIP 316.

Pedido de pagamento
:   Link ou QR code que começa com *zcash:* e já traz o endereço, o valor e, se houver, o memorando. A carteira monta o envio, e a pessoa só confere e aprova. Definido na ZIP 321.

Memorando
:   Mensagem de texto curta, de até 512 bytes, que pode acompanhar uma transação para um endereço blindado. Fica protegida por criptografia e só pode ser lida por quem envia, por quem recebe e por quem tiver uma chave de visualização.

Chave de visualização (*viewing key*)
:   Chave que permite a quem a recebe *ver* transações de uma carteira blindada, sem poder gastar o dinheiro. Existem dois tipos: a chave de **entrada**, que mostra apenas o que entra, e a chave **completa**, que mostra o que entra e o que sai. Serve para compartilhar informações de forma seletiva, por exemplo com uma pessoa de confiança. Veja a página [Chaves de visualização](trilha-5/13-chaves-de-visualizacao.md).

## Privacidade e criptografia

Prova de conhecimento zero
:   Técnica matemática que permite provar que algo é verdadeiro sem revelar a informação em si. É a base da privacidade na Zcash.

zk-SNARK
:   O tipo específico de prova de conhecimento zero usado pela Zcash. O nome é uma sigla em inglês e não precisa ser decorado para entender o resto do guia.

Estatísticas de uso (*analytics*)
:   Informações que um aplicativo envia à própria equipe sobre como ele é usado, como as telas abertas e os botões tocados. Algumas carteiras permitem desligar esse envio.

Relatório de falhas
:   Registro técnico que um aplicativo envia à equipe quando trava ou apresenta um erro, para ajudar a corrigir o problema.

Endereço IP
:   Número que identifica a sua conexão na internet, parecido com o endereço do remetente em um envelope. A Zcash protege os dados da transação, mas não esconde o IP.

Tor
:   Rede que faz a sua conexão passar por vários computadores no caminho, para esconder o endereço IP. Algumas carteiras de Zcash permitem ativá-la.

Nym
:   Rede que também esconde o endereço IP e, além disso, mistura as mensagens de muitas pessoas, para dificultar que se descubra quem enviou o quê. Veja a comparação entre carteiras na página [Carteira, passo a passo](trilha-3/07-carteira.md).

ZeroIndexer
:   Intermediário criado pela Shielded Labs para reduzir a ligação entre o endereço IP de uma pessoa e os envios que ela faz. Começou pela migração de saldo da pool Orchard para a Ironwood, etapa em que o valor fica visível. É um projeto novo, e a proteção ainda é parcial.

Selo (*note commitment*, compromisso da nota)
:   O que a rede enxerga de cada valor guardado no lado blindado: uma marca que permite acompanhar o registro sem ler o seu conteúdo.

Carimbo de gasto (*nullifier*, anulador)
:   Marca única publicada quando um valor blindado é gasto. Se o mesmo carimbo aparecer duas vezes, a segunda tentativa é recusada, o que impede o gasto duplo. O carimbo não revela de qual registro veio.

Halo
:   Técnica de provas de conhecimento zero que dispensa a cerimônia de configuração inicial exigida pelos primeiros zk-SNARKs.

## Ecossistema e governança

OpenZcash
:   Site e projeto de código aberto, criado por um membro da comunidade, que reúne dados públicos sobre o financiamento, a governança e o ecossistema da Zcash. Veja a página [Onde acompanhar a Zcash](trilha-4/14-onde-acompanhar.md).

Pool (pool blindada)
:   Conjunto de valores guardados com a mesma tecnologia de privacidade. A Zcash teve várias ao longo do tempo (Sprout, Sapling, Orchard) e, desde julho de 2026, tem também a Ironwood. Desde dezembro de 2026, a Sapling e a Orchard só aceitam saídas.

Ironwood
:   Pool blindada criada pela atualização NU6.3, em 28 de julho de 2026, que usa o circuito de provas corrigido. A pool anterior, a Orchard, passou a aceitar apenas saídas.

Atualização de rede (NU)
:   Mudança nas regras da Zcash que passa a valer em um momento combinado, depois que as equipes publicam o software novo e as pessoas que operam a rede o instalam. A sigla vem de *Network Upgrade*, como em NU6.3 e NU7. Veja a lista completa na página [Atualizações da rede e a história do protocolo](aprofundamento/atualizacoes-de-rede.md).

Bloco de ativação
:   Bloco escolhido com antecedência para marcar o início de uma atualização de rede. Como cada bloco tem um número, todos os computadores da rede sabem exatamente quando as regras novas passam a valer. A NU8, por exemplo, começou no bloco 3.685.000.

ZIP
:   *Zcash Improvement Proposal*, proposta de melhoria da Zcash. É um documento público em que qualquer pessoa pode sugerir uma mudança, que é discutida abertamente. Veja a página [ZIPs explicadas](referencia/zips-explicadas.md).

Recompensa de bloco
:   Moedas novas que a rede cria a cada bloco. Uma parte vai para quem minera, e outra parte financia o desenvolvimento da Zcash.

Emissão
:   Criação de ZEC novo pela própria rede, a cada bloco, por meio da recompensa de bloco. Segue regras públicas e nunca passa de 21 milhões de ZEC. Veja a página [Mineração, taxas e emissão](aprofundamento/mineracao-taxas-emissao.md).

Zatoshi
:   A menor parte de um ZEC, como o centavo do real: 1 ZEC = 100.000.000 de zatoshis. As taxas e a emissão são calculadas em zatoshis.

Zcash Community Grants (ZCG)
:   Comitê que escolhe e financia equipes independentes que trabalham em desenvolvimento e outros projetos de interesse público da Zcash.

Subvenção (*grant*)
:   Apoio financeiro dado a um projeto que beneficia a comunidade. Na Zcash, muitas são concedidas pela ZCG.

*Bounty*
:   Tarefa pequena com recompensa combinada, como traduzir um texto ou corrigir um erro.

Coinholder
:   Pessoa que tem ZEC. Na Zcash, os coinholders participam de votações sobre o uso de parte do fundo de desenvolvimento.

Fundo controlado por coinholders
:   Parcela de 12% da recompensa de bloco que, desde novembro de 2025, só pode ser usada conforme o voto de quem tem ZEC.

ZCAP
:   *Zcash Community Advisory Panel*, painel consultivo de pessoas da comunidade, organizado pela Zcash Foundation. Dá opiniões em votações e elege parte do comitê da ZCG. Veja a página [Como a Zcash decide](trilha-6/15-governanca-e-votacoes.md).

Votação consultiva
:   Consulta que mede o apoio da comunidade a uma ideia, sem alterar as regras da rede por si só. Para valer, a mudança precisa de uma ZIP e de uma atualização de rede.

Consenso aproximado (*rough consensus*)
:   Apoio amplo a uma ideia, mesmo sem todos concordarem. É o termo usado pelos organizadores das votações para dizer que uma proposta pode seguir adiante.

*Snapshot* (foto do saldo)
:   Registro dos saldos em um momento anunciado, usado para saber quem pode votar numa consulta de coinholders e com que peso.

Cofre (*lockbox*)
:   Fundo em que parte da recompensa de bloco fica guardada, sem poder ser gasta até que regras definidas permitam.

Mecanismo de Sustentabilidade da Rede (NSM)
:   Regra que permite retirar ZEC de circulação para que esse valor volte, no futuro, como recompensa de bloco. Recebe 60% das taxas, e a devolução começa por volta de 2031. A sigla vem de *Network Sustainability Mechanism*.

Divisão da recompensa (*halving*)
:   Momento programado em que a recompensa de bloco cai pela metade. O próximo da Zcash está previsto para cerca de novembro de 2028, no bloco 6.132.390.

Corretora (*exchange*)
:   Serviço onde se deposita dinheiro para comprar e vender criptomoedas. Enquanto a moeda está na corretora, quem controla as chaves é a corretora.

Troca (*swap*)
:   Conversão de uma criptomoeda em outra, feita por um serviço ou dentro de uma carteira.

Finanças descentralizadas (*DeFi*)
:   Serviços financeiros, como troca e empréstimo, que funcionam por programas em uma blockchain, sem um banco no meio.

NEAR Intents
:   Serviço que troca uma criptomoeda por outra. A pessoa diz o que tem e o que quer receber, e vários participantes disputam quem oferece o melhor preço. É usado por várias carteiras de Zcash. Veja a página [Zcash no dia a dia](trilha-6/17-zcash-no-dia-a-dia.md).

*Stablecoin* (moeda estável)
:   Criptomoeda criada para acompanhar o valor de outra moeda, em geral o dólar. A USDC é um exemplo.

P2P (pessoa a pessoa)
:   Negociação feita diretamente entre duas pessoas, sem uma empresa que guarde o dinheiro no meio. A sigla vem de *peer-to-peer*.

Computador quântico
:   Tipo de computador em desenvolvimento que, no futuro, poderá quebrar parte da criptografia usada hoje. A atualização NU8, de dezembro de 2026, trouxe as primeiras proteções da Zcash contra ele.

Tachyon
:   Projeto em desenvolvimento para uma nova versão do lado blindado da Zcash. Segundo a ZIP 219, é um dos passos para protegê-lo contra computadores quânticos.

Pós-quântico, pós-quântica
:   Que foi desenhado para resistir a computadores quânticos. Fala-se em criptografia pós-quântica e em sistema pós-quântico. Na Zcash, os endereços transparentes pós-quânticos usam assinaturas do tipo **Bonsai**. Veja a página [Tecnologia explicada](trilha-6/18-tecnologia-explicada.md).

Código aberto
:   Software cujo código pode ser lido, examinado e verificado por qualquer pessoa. Não significa, por si só, que ele seja seguro, mas permite a conferência.

Carteira de hardware
:   Aparelho dedicado que guarda as suas chaves fora do computador e do celular. Para movimentar o dinheiro, é preciso confirmar no próprio aparelho.

*Firmware*
:   Programa interno de um aparelho, como uma carteira de hardware. Precisa ser atualizado para acompanhar as novidades da rede.

Auditoria independente
:   Exame do código feito por especialistas de fora do projeto, em busca de falhas. Reduz os riscos, mas não garante que o programa seja perfeito.

Beta (versão de testes)
:   Versão que já pode ser usada, mas ainda está em teste e pode ter falhas ou mudar bastante.

Assinatura múltipla (*multisig*)
:   Forma de proteger uma conta em que a movimentação exige a aprovação de mais de uma chave. Algumas carteiras de Zcash oferecem isso com uma técnica chamada **FROST**.

Catraca (*turnstile*)
:   Regra da rede segundo a qual uma pool blindada só pode pagar o que já entrou nela. Limita o estrago caso uma pool tenha uma falha.

Chave de gasto
:   Chave que permite movimentar o dinheiro de uma conta. É derivada da frase-semente (*seed phrase*) e nunca deve ser compartilhada.

Divulgação seletiva
:   Possibilidade de mostrar partes das suas transações a quem você escolher, por exemplo com uma chave de visualização, sem abrir mão da privacidade diante do público.
