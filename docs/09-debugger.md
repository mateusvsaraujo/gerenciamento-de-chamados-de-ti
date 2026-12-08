# Documentação Parte 09: Uso do debugger

## Abertura de Chamados

**Objetivo:** Utilizei o debugger com o objetivo de poder acompanhar o fluxo do código e também observar o comportamento das variáveis durante a abertura de um chamado.



**Variáveis Observadas:**



1- `opcao = "1":` Armazena a opção que foi selecionada no menu.



2- `opcoes_validas = ["1", "2", "3", "4", "5", "6", "0"]:` Define as opções válidas do menu.



3- `nome_solicitante = "Mateus":` Recebe o nome do solicitante do chamado.



4- `titulo_chamado = "Monitor não liga":` Define o título do chamado.



5- `categoria = "hardware":` Define a categoria do chamado.



6- `prioridade = "alta":` Define a prioridade do chamado.



7- `status = "aberto":` Define o status do chamado.



8- `novo_chamado = lista com os 6 itens de descrição do chamado:` Recebe as informações de cadastro do novo chamado.



9- `chamados = lista de listas:` Recebe os chamados cadastrados.



10- `identificador_chamados = 1 > 2:` Identifica os chamados com números que começam a partir de 1.



**Conclusão:** Analisando o fluxo do código e as variáveis, pude observar o comportamento do programa e a função de cada variável. Cada uma tem uma importância no código e faz com que ele seja executado corretamente. Durante a execução do código, acompanhamos o método append, que é responsável por adicionar um item a uma lista. Nesse caso, foi adicionado o novo chamado à lista de chamados.



**Evidência:** ![Depuração da abertura de chamado](../img/09-debugger/debugger-01-abertura-chamado.png)

## Busca de Chamados

**Objetivo:** Utilizei o debugger com o objetivo de observar o fluxo do código durante uma busca por chamados cadastrados.



**Variáveis Observadas:**



1- `opcao = "3":` Armazena a opção de busca selecionada no menu.



2- `buscar_chamados = "MONITOR":` Armazena o termo pesquisado e recebe o texto convertido para minúsculas.



3- `chamados = lista contendo 1 chamado:` Armazena todos os chamados cadastrados no sistema.



4- `chamado = lista com os 6 elementos:` Recebe o registro a cada iteração do laço for.



5- `encontrado = False > True:` Indica se algum dos chamados corresponde ao termo solicitado.



6- `identificador_chamados = 2:` Armazena o identificador que irá identificar o próximo chamado.



**Conclusão:** Após analisar o fluxo de código de busca de um chamado, pude entender melhor como funciona a execução do código. Observei também métodos importantes, como o .lower(), que é responsável por converter entradas maiúsculas em minúsculas, e compreendi o funcionamento do laço for, que percorre os chamados cadastrados e encontra o termo pesquisado referente ao chamado.



**Evidência:** ![Depuração da busca de um chamado](../img/09-debugger/debugger-02-busca-chamado.png)

## Alteração de Status

**Objetivo:** Utilizei o debugger com o objetivo de observar uma alteração de status durante o fluxo do código.



**Variáveis observadas:**



1- `opcao "4":` Armazena a opção selecionada no menu.



2- `id_chamados = 1:` Armazena o ID informado pelo usuário.



3- `chamados:` Lista de listas.



4- `chamado Registro de ID 1:` Representa o chamado analisado no for.



5- `encontrado False > True:` Indica se o chamado foi localizado.



6- `status_anterior "aberto":` Preserva o status original.



7- `novo_status: em atendimento:` Armazena o novo status informado.



8- `status_permitidos: ["aberto", "em andamento", "concluido"]:` Define os status aceitos pelo programa.



**Conclusão:** Durante a depuração do código, pude analisar o comportamento do programa quanto à alteração de status, desde a conversão do ID para número inteiro até a alteração da variável novo_status para novo_status.strip().lower(), que permitiu converter a entrada do novo status de letras maiúsculas para letras minúsculas com o lower() e retirar os espaços tanto do início quanto do final do novo status com o strip().



**Evidência:** ![Depuração da alteração de status](../img/09-debugger/debugger-03-alteracao-status.png)

## Entrada inválida

**Objetivo:** Utilizei o debugger com o objetivo de analisar o comportamento de entradas inválidas no código.



**Variáveis observadas:**



1- `opcao = "4":` Armazena a opção selecionada no menu.



2- `id_chamados 1:` Preservou o valor anterior, pois a conversão de "abc" falhou.



3- `encontrado True:` Preservou o valor da operação anterior, pois não foi reinicializada.



**Conclusão:** Após finalizar a depuração de entradas inválidas, pude observar o comportamento do programa ao tentar digitar um ID não numérico. Observei também a mensagem de erro após a execução do try e do except, que apresentou a mensagem de ID inválido.



**Evidência:** ![Depuração de entrada inválida](../img/09-debugger/debugger-04-entrada-invalida.png)
