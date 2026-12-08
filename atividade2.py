print("programa que analisa o total a pagar")

valor_da_compra = float(input("por favor,insira o valor da sua compra em reais: "))

print("para dinheiro ou pix a vista disque : 1")
print("para cartão pago a vista disque : 2")
print("para parcelamento em até 3 vezes disque : 3")
print("para parcelamento em mais de 3 vezes disque : 4")
forma_de_pagamento = int(input("por favor,insira qual a forma de pagamento conforme as informações ditas acima: "))

if forma_de_pagamento == 1:
    valor_desconto = (valor_da_compra * 0.10) 
    valor_total = valor_da_compra - valor_desconto
    print(f"o valor total da compra é de : {valor_total:.2f}")
elif forma_de_pagamento == 2:
    valor_desconto = (valor_da_compra * 0.05) * 100
    valor_total = valor_da_compra - valor_desconto
    print(f"o valor total da compra é de : {valor_total:.2f}")
elif forma_de_pagamento == 3:
    valor_total = valor_da_compra
    print(f"o valor total da compra é de : {valor_total:.2f}")
elif forma_de_pagamento == 4:
    valor_total = valor_da_compra + (valor_da_compra * 0.15)
    print(f"o valor total da compra é de : {valor_total:.2f}")
else:
    print("insira um valor válido por favor!")

