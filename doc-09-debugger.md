# Documentação Parte 09: Uso do debugger.

## Abertura de Chamados.

**Objetivo:** 
Utilizei o debugger com o objetivo de poder acompanhar o fluxo do código e também observar o comportamento das variáveis durante a abertura de um chamado

**Variáveis Observadas:**

1-` opcao = "1":` Armazena a opção que foi selecionada no menu

2-` opcoes_validas =["1", "2", "3", "4", "5", "6", "0"]:` Define as opções válidas do menu

3-` nome_solicitante = "Mateus":` Recebe o nome do solicitante do chamado

4-` titulo_chamado = "Monitor não liga":` Define o titulo do chamado

5-` categoria = "hardware":` Define a categoria do chamado

6-` prioridade = "alta":` define a prioridade do chamado

7-` status = "aberto":` define o status do chamado

8-` novo_chamado = lista com os 6 itens de descrição do chamado:` Recebe as inbformações de cadastro do novo chamado

9-` chamados = lista de listas:` Recebe os chamados cadastrados 

10-` identificador_chamados = 1 > 2:` Identifica os chamados com números que começam a partir de 1

**Conclusão:**
Analisando o fluxo do código e as variaveis, pude observar  o comportamento do programa e a função de cada variavel
cada uma tem uma importância no código e faz com que ele seja executado corretamente, durante a execução do código acompanhamos o metódo append que é responsavél por aidicionar um item a uma lista, nesse caso foi adicionado o novo chamado na lista de chamados.

**Evidência:** 
![Depuração abertura de chamado](evidencias-debugger/debugger-01-abertura-chamado.png)


## Busca de Chamados.

**Objetivo:** 
utilizei o debugger com o objetivo de observar o fluxo do código durante uma busca por chamados cadastrados

**Variáveis Observadas:**

1- `opcao = "3":` Armazena a opção de buisca selecionada no menu 

2- `buscar_chamados = "MONITOR":` Armazena o termo pesquisado e recebe o 
texto convertido para minusculas

3- `chamados = lista contendo 1 chamado:` Armazena todos os chamados 
cadastrados no sistema

4- `chamado = lista com os 6 elementos:` Recebe o registro a cada laço do 
for

5- `encontrado = False > True:` Indica se algum dos chamados corresponde ao termo solicitado

6- `identificador_chamados = 2:` Armazena o identificador que irá identificar o próximo chamado

**Conclusão**
Após analisar o fluxo de código de busca de um chamado, pude entender melhor como funciona a execução do código. observei também métodos importantes como o .lower() que é responsavel por converter entradas maiusculas em minusculas, e compreendi o funcionamento do laço for que percorre os chamados cadastrados e encontra o termo pesquisado referente ao chamado

**Evidência**
![depuração busca de uma chamado](evidencias-debugger/debugger-02-busca-chamado.png)


## Alteração de Status.

**Objetivo:**
Utilizei o debugger com o objetivo de observar uma alteração de status durante o fluxo do código

**Variáveis observadas:**

1- `opcao "4":` Armazena a opção selecionada no menu

2- `id_chamados = 1:` Armazena o ID informado pelo usuário

3- ``chamados:` Lista de listas

4- `chamado Registro de ID 1:` Representa o chamado analisado no for

5- `encontrado False > True:` Indica se o chamado foi localizado 

6- `status_anterior "aberto":` Preserva o status original

7- `novo_status: em atendimento:` Armazena o novo status informado

8- `status_permitidos: ["aberto", "em andamento", "concluido"]:` Define os status aceitos pelo programa

**Conclusão**
Durante a depuração do código, pude analisar o comportamento do programa quanto a alteração de status, desde a conversão de ID para número inteiro até a alteração da variavel novo_status para novo_status.strip().lower() que permitiu converter a entrada do novo status de letras maiusculas para letras minusculas com o lower, e a retirada de espaços tanto do inicio quanto do final do novo status com strip

**Evidência**
![depuração alteração de status](evidencias-debugger/debugger-03-alteracao-status.png)

## Entrada inválida.

**Objetivo** 
Utilizei o debugger com o objetivo de analisar o comportamento de entradas inválidas no código.

**Variáveis observadas:**

1- `opcao = "4":` Armazena a opção selecionada no menu

2- `id_chamados 1:` preservou o valor anterior pois a conversão de "abc" falhou 

3-`encontrado True:` Preservou o valor da operação anterior pois não foi reinicializada

**Conclusão**
Após finalizar a depuração de  entradas inválidas pude observar o comportamento do programa ao tentar digitar um id não númerico, observei também a mensagem de erro após a execução do try e except que apresentou a mensagem de id inválido.

**Evidência**
![depuração entrada inválida](evidencias-debugger/debugger-4-entrada-invalida.png)


