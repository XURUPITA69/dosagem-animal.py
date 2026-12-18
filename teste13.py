import math
print('Vamos calcular a dosagem do vermifugo do pet')
gt1 = input('Digite o nome do pet: ')
kg1 = float(input('Digite o peso do pet em kg: '))
dpkg= float(input('Quantos ml do vermifugo para cada kg do pet: '))
dose = kg1 * dpkg
print('pet {} que pesa {} kg, deve receber {:.2f} ml do vermifugo'.format(gt1, kg1, dose,math.trunc(dose)))
print('Daqui a 90 dias {} tera que tomar novamente o vermifugo'.format(gt1))