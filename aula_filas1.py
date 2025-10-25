vetorExemplo = ['Computador', 'Celular', 'Carteira', 'Smartwatch']
print (vetorExemplo)

status = 0
statusPilha = "S"

while status != 0:
    statusPilha = input("Deseja remover um item da pilha? S/N:  ")

    if statusPilha == "S":
        vetorExemplo.pop()
    else:
        status=int(input("Digite 1 se desejar sair do programa e 0 se desejar continuar: "))

print ("Fim do programa")
