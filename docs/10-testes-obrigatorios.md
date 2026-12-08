# Documentação Parte 10: Casos de testes obrigatórios

## Teste 01 Iniciar com lista vazia

**Entrada:**

Selecionei a opção 2 (Listar chamados) sem cadastrar nenhum chamado.

**Resultado esperado:**

O programa deverá informar que a lista de chamados está vazia.

**Resultado obtido:**

O programa exibiu a mensagem "A lista de chamados está vazia".

**Evidência:**

![caso de teste lista vazia](../img/10-testes-obrigatorios/doc-10-img-1.png)


## Teste 02 Cadastrar 3 chamados

**Entrada:**

Selecionei a opção 1 e cadastrei 3 chamados. Depois, selecionei a opção 2 para listá-los.

**Resultado esperado:**

O programa deverá retornar a lista de chamados com as informações dos 3 chamados cadastrados.

**Resultado obtido:**

O programa retornou a lista de chamados com os 3 chamados cadastrados corretamente.

**Evidência:**

![teste criando chamados](../img/10-testes-obrigatorios/doc-10-img-2.png)


## Teste 03 Cadastrar prioridade inválida

**Entrada:**

Selecionei a opção 1 e tentei cadastrar um chamado com prioridade "urgente". Essa prioridade não está definida no nosso código como uma prioridade disponível.

**Resultado esperado:**

O programa deverá rejeitar a prioridade inválida e retornar ao menu.

**Resultado obtido:**

O programa exibiu uma mensagem de erro e retornou ao menu.

**Evidência:**

![teste prioridade inválida](../img/10-testes-obrigatorios/doc-10-img-3.png)


## Teste 04 Buscar um termo existente

**Entrada:**

Selecionei a opção 1 e cadastrei um novo chamado. Em seguida, selecionei a opção 3 para buscar chamados e informei o termo "MICROFONE".

**Resultado esperado:**

O programa deverá retornar o chamado cadastrado que contém o termo usado na busca, independentemente do uso de letras maiúsculas ou minúsculas.

**Resultado obtido:**

O programa retornou corretamente o chamado que contém o termo da busca.

**Evidência:**

![teste busca chamados](../img/10-testes-obrigatorios/doc-10-img-4.png)


## Teste 05 Buscar um termo inexistente

**Entrada:**

Selecionei a opção 1 e cadastrei um novo chamado. Em seguida, selecionei a opção 3 e realizei uma busca com o termo inexistente "Mouse".

**Resultado esperado:**

O programa deverá retornar uma mensagem dizendo que nenhum chamado foi encontrado.

**Resultado obtido:**

O programa retornou a mensagem "Nenhum chamado foi encontrado".

**Evidência:**

![teste termo inexistente](../img/10-testes-obrigatorios/doc-10-img-5.png)


## Teste 06 Alterar um chamado existente

**Entrada:**

Selecionei a opção 4, informei o ID 1 e alterei o status do chamado para "em atendimento".

**Resultado esperado:**

O programa deverá alterar o status do chamado, exibir o status anterior e o novo status e retornar ao menu.

**Resultado obtido:**

O programa alterou o status do chamado de "aberto" para "em atendimento", exibiu os dois status e retornou ao menu.

**Evidência:**

![teste alterar chamado existente](../img/10-testes-obrigatorios/doc-10-img-6.png)


## Teste 07 Tentar alterar ID inexistente

**Entrada:**

Selecionei a opção 4 para alterar o status e usei o número 999 como ID.

**Resultado esperado:**

O programa deverá informar que o ID não foi encontrado e retornar ao menu.

**Resultado obtido:**

O programa exibiu a mensagem "Número de Id não encontrado" e retornou ao menu.

**Evidência:**

![teste tentar alterar id inexistente](../img/10-testes-obrigatorios/doc-10-img-7.png)


## Teste 08 Remover um chamado

**Entrada:**

Selecionei a opção 5 para remover o chamado. Em seguida, digitei o ID 1 e, por último, confirmei a exclusão digitando "sim".

**Resultado esperado:**

O programa deverá remover o chamado selecionado, apresentar a mensagem "Chamado removido com sucesso" e retornar ao menu.

**Resultado obtido:**

O programa apresentou a mensagem "Chamado removido com sucesso" e retornou ao menu.

**Evidência:**

![teste remoção de chamado](../img/10-testes-obrigatorios/doc-10-img-8.png)


## Teste 09 Informar ID não numérico

**Entrada:**

Selecionei a opção 4 para alterar o status. Em seguida, digitei "abc" no campo de ID.

**Resultado esperado:**

O programa deverá tratar a entrada inválida, apresentar uma mensagem de erro e retornar ao menu sem encerrar sua execução.

**Resultado obtido:**

O programa apresentou a mensagem "Id digitado é inválido" e retornou ao menu.

**Evidência:**

![teste entrada não numérica](../img/10-testes-obrigatorios/doc-10-img-9.png)


## Teste 10 Gerar resumo

**Entrada:**

Selecionei a opção 6 para gerar o resumo operacional de chamados.

**Resultado esperado:**

O programa deverá retornar o resumo dos chamados cadastrados, apresentando a quantidade total de chamados, a quantidade de chamados abertos, em atendimento, concluídos e com prioridade alta.

**Resultado obtido:**

O programa retornou o resumo dos chamados cadastrados, contendo informações sobre o total de chamados, os chamados abertos, os chamados em atendimento, os chamados concluídos e os chamados com prioridade alta.

**Evidência:**

![teste gerando resumo](../img/10-testes-obrigatorios/doc-10-img-10.png)


## Teste 11 Sair pelo menu

**Entrada:**

Selecionei a opção 0 para sair do menu.

**Resultado esperado:**

O programa deverá encerrar sua execução de maneira controlada e retornar ao terminal.

**Resultado obtido:**

O programa encerrou sua execução e retornou ao terminal sem apresentar erros.

**Evidência:**

![teste encerramento controlado](../img/10-testes-obrigatorios/doc-10-img-11.png)



