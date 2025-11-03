# Entrada dos dados pessoais
peso = float(input('Digite seu peso em kg: '))
altura = int(input('Digite sua altura em centimetros: '))
idade = int(input('Digite sua idade em anos: '))

#variaveis de cálculo
taxa_met = (peso * 10) + (altura * 6.25) - (idade * 5) + 5
taxa_comtreino = taxa_met * 1.6 - 600
prot = peso * 2
gord = peso * 1
carb = (taxa_comtreino - (prot * 4 + gord * 9)) / 4
caltotal = (prot * 4) + (gord * 9) + (carb * 4)
agua = peso * 50 / 1000

#resultados finais
print(f'Sua taxa de metabolismo basal é de {taxa_met:.2f} calorias.\n')
print(f'Se você treina de 3 a 5 dias na semana sua taxa é de {taxa_comtreino:.2f} calorias.\n')
print('Você deve consumir para perder gordura:')
print('{:.2f} gramas de proteina por dia.'.format(prot))
print('{:.2f} gramas de gordura por dia.'.format(gord))
print('{:.2f} gramas de carboidrato por dia.'.format(carb))
print('E você deve ingerir {:.2f}L de água por dia.'.format(agua))