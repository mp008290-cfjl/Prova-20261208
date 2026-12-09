valores = [
    ("PR", 41, 42, 43, 44, 45, 46), 
    ("AC", 68), ("ES", 27, 28), ("SC", 47, 48, 49), 
    ("PE", 81), 
    ("MA", 98, 99), ("PA", 91, 93, 94), ("PB", 81), ("SE", 79), 
    ("AL", 82), ("AM", 92, 97), ("AP", 96), ("BA", 71, 73, 74, 75, 77), ("DF", 61), ("MS", 67), 
    ("MT", 65, 66), ("PI", 89), ("RN", 84), ("RO", 95), ("RR", 95), ("RS", 51, 53, 54, 55), 
    ("CE", 85), ("TO", 63), 
    ("GO", 61, 62, 64), 
    ("MG", 31, 32, 33, 34, 35, 37, 38), ("RJ", 21, 22, 24), ("SP", 11, 12, 13, 14, 15, 16, 17, 18, 19), 
]

print("Programa para calcular o IPVA a ser pago por um veículo")
print()

estado = int(input("Informe o ddd: "))

percentual = 0
encontrado = False
for x in valores:
    if x[0] == estado:
        percentual = x[1]
        encontrado = True
        break
    
    


print()
if encontrado:
    print(f"o ddd {valores}, é do {estado},")
else:
    print(f"O estado {estado} é inválido")

