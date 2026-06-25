import sys
opcao = int(input("Informe sua opção: [1] Sacar \n [2] Extrato: \n"))
if opcao == 1:
    valor = float(input("Quantia para o saque: "))
elif opcao == 2:
    print("Exibindo extrato. Aguarde...")
else:
    sys.exit("Opção inválida")