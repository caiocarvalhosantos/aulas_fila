vetorExemplo = ['Computador', 'Celular', 'Carteira', 'Smartwatch']
print (vetorExemplo)

status = 0
statusPilha = "S"

    statusPilha = input("1 - Remover o ultimo termo, 2 - Inserir valor na pilha, 3 -listar topo da pilha, insira qualquer outro digito")

    if statusPilha == "1":
        vetorExemplo.pop()
        print(vetorExemplo)
    elif statusPilha=="2":
        vetorExemplo.append(input("Digite o valor a ser inserido na pilha:  "))
        print (vetorExemplo)
    elif statusPilha=="3":
        vetorExemplo(-1)
        print (vetorExemplo)
        

print ("Fim do programa")
