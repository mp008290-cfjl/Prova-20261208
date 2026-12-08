def funcao_tripla(numero_solicitado):
    return 3 * (numero_solicitado * numero_solicitado) - 3

print("programa para fazer a operação 3x(2) - 3")
print()

numero_x = float(input("por favor, insira um número a sua escolha: "))

resultado_da_operacao = funcao_tripla(numero_x)

print(f"o resultado dessa operação é: {resultado_da_operacao}")