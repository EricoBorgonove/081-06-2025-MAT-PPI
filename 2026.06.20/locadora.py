'''
A locadora de carros precisa da sua ajuda para cobrar seus serviços. 
Escreva um programa que pergunte a quantidade de Km percorridos por um 
carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule 
o preço total a pagar, sabendo que o carro custa R$90 por dia e R$0,20 por Km rodado. 
'''

valor_dia_aluguel = float (input("Digite o valor da diária de aluguel: "))
valor_km_aluguel = float (input("Digite o valor do km percorrido no aluguel: "))




dias_aluguel = int(input("Digite quantos dias de aluguel: "))
km_percorrido = float(input("Digite a quantidade de km percorrido: "))

valor_pagar = dias_aluguel * valor_dia_aluguel + km_percorrido * valor_km_aluguel

#print ("Valor a pagar: ", valor_pagar)
print (f"Valor a pagar: {valor_pagar}")