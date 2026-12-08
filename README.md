# Sistema de gerenciamento de chamados de TI

## Objetivo:

O sistema de gerenciamento de chamados de TI é um programa que foi desenvolvido na linguagem Python, que tem como principal objetivo permitir cadastrar chamados e acompanhar a solicitação por meio de um menu de opções.

## Estrutura dos Dados:

Durante a elaboração do programa, utilizei uma lista principal de chamados que armazena outras listas, nas quais foi possível armazenar os chamados cadastrados.
Cada chamado possui 6 campos de informações.

0. `ID`
1. `Solicitante`
2. `Título`
3. `Categoria`
4. `Prioridade`
5. `Status`

Podemos acessar os 6 elementos através de índices, que começam em "0". É importante guardar essa regra para não acessar um índice incorretamente.
Outra parte importante do código é o método append(), que é o responsável por adicionar cada novo chamado cadastrado ao final da lista.

## Fluxo do programa:

1- Durante a execução do programa, inicialmente, o usuário tem acesso às opções do menu. Ao escolher uma opção, o menu deverá informar os próximos passos referentes à opção escolhida. Ao selecionar a opção 1, o usuário poderá cadastrar um novo chamado, adicionando as informações de cadastro, como nome do solicitante, título, categoria e prioridade.

2- Após cadastrar um chamado, o usuário poderá listá-lo usando a opção 2, que permite listar chamados.

3- A opção 3 nos permite buscar chamados usando termos para identificar o chamado em questão. Essa opção é muito útil quando existem muitos chamados cadastrados.

4- Já a opção 4 nos permite alterar o status de um chamado entre aberto, em atendimento e concluído.

5- A opção 5 permite ao usuário remover chamados.

6- A opção 6 exibe um resumo operacional de chamados.

7- A opção 0 encerra o programa de maneira controlada.

É importante também mencionar o `while True`, que é responsável por manter o menu em execução continuamente. Também foi utilizado o `continue`, que interrompe a iteração e permite retornar ao início do laço. Já o `break` encerra o laço e permite finalizar o programa.

## Validações:

Durante o desenvolvimento do programa, implementei regras para entradas inválidas. Assim, o programa pode exibir uma mensagem de erro ou encerrar de maneira controlada.

### Exemplos:

```
Opção inexistente no menu    Exibir mensagem de erro e retornar ao menu

Nome do solicitante vazio    Impedir o cadastro

Título vazio    Impedir o cadastro

Categoria vazia    Impedir o cadastro

Prioridade vazia    Impedir o cadastro

Prioridade não permitida    Rejeitar o cadastro

ID não numérico    Tratar a exceção ValueError

ID inexistente    Informar que o chamado não foi encontrado

Status inválido    Impedir a alteração do status

Confirmação inesperada na remoção    Não remover o chamado sem confirmação válida
```

## Testes

### Cenários e instruções para reproduzir os testes

Para reproduzir os testes, o usuário deverá acessar o diretório do projeto e executar python3 chamados.py.

Lista vazia    Selecionar a opção 2 sem cadastrar chamados.

Cadastro de três chamados    Selecionar a opção 1 três vezes e depois a opção 2.

Prioridade inválida    Cadastrar um chamado com prioridade urgente.

Busca existente    Selecionar a opção 3 e pesquisar um termo cadastrado.

Busca inexistente    Pesquisar um termo que não esteja cadastrado.

Alteração de status    Selecionar a opção 4 e informar um ID existente e um status válido.

ID inexistente    Selecionar a opção 4 e informar o ID 999, desde que não exista.

Remoção de chamado    Selecionar a opção 5, informar um ID existente e confirmar com sim.

ID não numérico    Selecionar a opção 4 e informar abc.

Resumo operacional    Cadastrar chamados e selecionar a opção 6.

Encerramento    Selecionar a opção 0.

[Documentação completa dos testes e evidências](docs/10-testes-obrigatorios.md)

[Documentação do uso do debugger](docs/09-debugger.md)


## Limitações:

No programa, existem algumas limitações, como, por exemplo:

1. Os chamados são armazenados em memória e perdidos quando o programa é encerrado.

2. O código ainda não está dividido em funções específicas para cada operação.

3. O usuário interage com o sistema exclusivamente pelo terminal.

4. Recursos que poderão ser implementados após aprendermos conteúdos mais avançados.

### Melhorias Futuras

Armazenamento de chamados em arquivos ou bancos de dados.

Organização do código em funções.

Utilização de dicionários para representar os chamados.

Desenvolvimento de uma interface gráfica ou web.

Implementação de testes automatizados.

## Problemas encontrados

**Problema-1:**

Ao informar uma opção inválida, o programa retornava ao menu principal sem apresentar uma mensagem de erro ao usuário.

**Evidência**

![Menu sem validação de entrada](img/11-README/11-img-01.png)


**Hipótese**

O programa não possuía uma condição para verificar se a opção digitada estava entre as opções permitidas.

**Teste**

Para investigar essa hipótese, realizei testes informando entradas inválidas no menu e observei o comportamento do programa.

**Correção**
```python
opcoes_validas = ["1", "2", "3", "4", "5", "6", "0"]

if opcao not in opcoes_validas:
    print("Entrada inválida. Tente novamente")
    continue
```

**Validação**

Após implementar a correção, testei novamente o programa com entradas inválidas e confirmei a exibição da mensagem de erro.

![validação da correção do menu](img/11-README/11-img-04.png)


**Problema-2:**

Durante os testes, observei que o programa não permitia cadastrar um chamado quando a prioridade era digitada com letras maiúsculas, mesmo sendo uma prioridade válida.

**Evidências:**

![prioridade antes da correção](img/11-README/11-img-02.png)



**Hipótese:**

O programa estava diferenciando letras maiúsculas de minúsculas, pois não utilizava um método para padronizar a entrada da prioridade antes da validação.

**Teste:**

Investiguei o problema realizando testes durante o cadastro de chamados. Ao informar a prioridade "Alta", percebi que o programa rejeitava o cadastro, enquanto a prioridade "alta" era aceita. Identifiquei que faltava utilizar o método lower() para padronizar as entradas.

**Correção**


O trecho do código ficou assim após a correção.
O método .strip() é responsável por retirar espaços das extremidades, enquanto o .lower() converte entradas maiúsculas em entradas minúsculas.

```python
prioridade = input("Qual é a prioridade do chamado?: ").strip().lower()
```

**Validação:**


Após as correções, a prioridade "Alta" passou a ser aceita, enquanto a prioridade urgente continuou sendo rejeitada, e o programa retornou normalmente ao menu.

![prioridade após a correção](img/11-README/11-img-03.png)
 








