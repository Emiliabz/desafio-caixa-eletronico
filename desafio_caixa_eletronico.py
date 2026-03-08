"""
DESAFIO: Simulador de Caixa Eletrônico
-------------------------------------------------------------------------
Enunciado:
Crie um programa que simule o funcionamento de um caixa eletrônico. 
No início, pergunte ao usuário qual será o valor a ser sacado 
(número inteiro) e o programa vai informar quantas cédulas de cada 
valor serão entregues.

Obs: Considere que o caixa possui cédulas de R$200, R$50, R$20, R$10 e R$2.

Destaques:
- Uso de estrutura de repetição para subtrair montantes.
- Lógica de troca de cédulas (da maior para a menor).
-------------------------------------------------------------------------
"""

print('=' * 30)
print('{:^30}'.format('BARBOZA UNIBANCO SA.'))
print('=' * 30)

valor = int(input('Que valor você quer sacar? R$'))
total = valor
cedula = 200
total_cedulas = 0

while True:
    if total >= cedula:
        total -= cedula
        total_cedulas += 1
    else:
        if total_cedulas > 0:
            print(f'Total de {total_cedulas} cédulas de R${cedula}')


        if cedula == 200:
            cedula = 50
        elif cedula == 50:
            cedula = 20
        elif cedula == 20:
            cedula = 10
        elif cedula == 10:
            cedula = 2

        total_cedulas = 0

        if total == 0:
            break

print('=' * 30)
print('Saque realizado com sucesso! Volte sempre.')