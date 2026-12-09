def busca_dados_arquivo():
    dados = {}

    arquivo = open("hw_25000.csv", mode="r", encoding="utf8")
    try:
        for linha in arquivo:
            partes = linha.split(",")
            if len(partes) == 3:
                n_sequencial = partes[0]
                altura = partes[1]
                peso = partes[2]
                dados[altura] = (n_sequencial, peso)
    finally: 
        arquivo.close()

    return dados

print("as moedas de cada país e suas conversões")
print()

dados = busca_dados_arquivo()


sigla = input("informe a sigla do país desejado: ").upper()

print()
if sigla in dados:
    print(f"nome do país: {dados[sigla][0]}")
    print(f"capital: {dados[sigla][1]}")
else:
    print("sigla não encontrada")
