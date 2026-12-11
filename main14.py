ano = int(input("Digite um ano de 1 a 2026 e verifique se ele é bissexto: "))
calculo = ano % 4

if calculo == 0:
    print("seu ano é bissexto")
else:
    print("não é bissexto")