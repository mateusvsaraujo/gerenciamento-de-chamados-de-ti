chamados = []   #Lista vazia que armazenará os chamados
identificador_chamados = 1  # Inicializa o contador para que o primeiro chamado receba o id 1

while True:
    print("""
1- Abrir chamado
2- Listar chamados
3- Buscar chamados
4- Alterar status
5- Remover chamados
6- Resumo operacional
0- Sair
""")

    opcao = input("Escolha uma opção: ")# A variavel (opcao) armazenará a resposta do úsuario
    opcoes_validas = ["1", "2", "3", "4", "5", "6", "0"]
    if opcao not in opcoes_validas:
        print("Entrada inválida. Tente novamente")
        continue

    if opcao == "0":
        break # interrompe o laço while 

    
    if opcao == "1":
        nome_solicitante = input("Qual o nome do solicitante?: ")
        titulo_chamado = input ("Qual é o título do chamado?: ")
        categoria = input("Qual é a categoria do chamado?: ")
        prioridade = input("Qual é a prioridade do chamado?: ").strip().lower()

        if prioridade == "média":
            prioridade = "media"

        if not nome_solicitante.strip():
            
            print("O nome do solicitante não pode estar vazio")
            continue


        if not titulo_chamado.strip():
            print("O titulo do chamado não pode estar vazio")
            continue

        if not categoria.strip():
            print("A categoria não pode estar vazia")
            continue

        if not prioridade.strip():
            print("A prioridade não pode estar vazia")
            continue

        prioridades_permitida = ["baixa", "media", "alta"]
        if prioridade not in prioridades_permitida:
            print("Prioridade não permitida")
            continue

        status = "aberto"
        novo_chamado = [identificador_chamados, nome_solicitante, titulo_chamado, categoria, prioridade, status]
        chamados.append(novo_chamado)

        identificador_chamados += 1

    if opcao == "2":   
        if len(chamados) == 0:
            print("A lista de chamados está vazia")

        else:
          for chamado in chamados:
            print(
            f"ID: {chamado[0]}\n"
            f"Solicitante: {chamado[1]}\n"
            f"Título: {chamado[2]}\n"
            f"Categoria: {chamado[3]}\n"
            f"Prioridade: {chamado[4]}\n"
            f"Status: {chamado[5]}\n"
    )

    if opcao == "3":
        buscar_chamados = input("Digite o termo que deseja buscar: ")
        buscar_chamados = buscar_chamados.lower().strip()

        if not buscar_chamados:
            print("O termo de busca não pode estar vazio")
            continue

        encontrado = False        

        for chamado in chamados:
            if buscar_chamados in chamado[1].lower()\
                or buscar_chamados in chamado[2].lower()\
                or  buscar_chamados in chamado[3].lower():

                print("-" * 40)
                print(f"Solicitante: {chamado[1]}")
                print(f"Título: {chamado[2]}")
                print(f"Categoria: {chamado[3]}")
                print("-" * 40)

                encontrado = True
        if not  encontrado:
            print("-" * 40)
            print("Nenhum chamado foi encontrado")
            print("-" * 40)

    if opcao == "4":    
            try:
                id_chamados = int(input("Digite o ID do chamado: "))
            except ValueError:
                print("Id digitado é inválido")
                continue

            encontrado = False
            for chamado in chamados:
                if id_chamados == chamado[0]:
                    encontrado = True
                    status_anterior = chamado[5]

                    novo_status = input("Digite o novo status do chamado: ")
                    novo_status = novo_status.strip().lower()

                    if novo_status == "concluído":
                        novo_status = "concluido"

                    status_permitidos = ["aberto", "em atendimento", "concluido"]

                    if novo_status not in status_permitidos:
                        print("Status inválido")
                        break

                    chamado[5] = novo_status
                    print(f"Status anterior: {status_anterior}")
                    print(f"Novo status: {novo_status}")
                    break

            if not encontrado:
                    print("Número de Id não encontrado")

    if opcao == "5": 
            try: 
                remover_id = int(input("Digite o ID do chamado que será removido: "))  

            except ValueError:
                print("Id inválido")
                continue

            encontrado = False

            for chamado in chamados:
                if remover_id == chamado[0]:
                    encontrado = True

                    confirmacao = input("Deseja mesmo remover o chamado? Sim/Não: ")
                    confirmacao = confirmacao.strip().lower()

                    if confirmacao == "sim":
                        chamados.remove(chamado)
                        print("Chamado removido com sucesso")

                    elif confirmacao == "não":
                        print("Remoção do chamado cancelada")

                    else:
                        print("Resposta inválida")
                    break
                    
            if not encontrado:
                print("Chamado não encontrado")

    if opcao == "6": 
        total_chamados = len(chamados) 
        print(f"Total de chamados: {total_chamados}")

        chamados_abertos = 0
        chamados_em_atendimento = 0
        chamados_concluidos = 0
        prioridade_alta = 0
        for chamado in chamados:
            if chamado[5] == "aberto":
                chamados_abertos += 1

            elif chamado[5] == "em atendimento":
                chamados_em_atendimento += 1

            elif chamado[5] == "concluido":
                chamados_concluidos += 1

            if chamado[4] == "alta":
                prioridade_alta +=1


        print(f"Quantidade de chamados abertos: {chamados_abertos}")
        print(f"Quantidade de chamados em atendimento: {chamados_em_atendimento}")
        print(f"Quantidade de chamados concluidos: {chamados_concluidos}")
        print(f"Quantidade de chamados com prioridade alta: {prioridade_alta}")
        





