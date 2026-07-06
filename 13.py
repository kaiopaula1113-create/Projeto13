valor = int(input('digite um número: '))
u = valor // 1 % 10
d = valor // 10 % 10
c = valor // 100 % 10
m = valor // 1000 % 10
print('A unidade desse número é: {} '.format(u))
print('A dezena desse número é: {}'.format(d))
print('A centena desse número é: {}'.format(c))
print('A milhar desse número é: {}'.format(m))