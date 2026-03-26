a = float(input('Digite um número: '))

print (' para soma utilize +, para subtração utilize - , para multiplicação utilize * e, ' 
'para divisão utilize /, para potência utilize ** e para módulo utilize % ')

operacao = input('Digite a operação desejada: ')

b = float(input('Digite um segundo número: '))

if operacao == '+':
    print(a+b)

elif operacao == '-':
    print(a-b)

elif operacao == '*':
    print(a*b)

elif operacao == '/':
    print(a/b)

elif operacao =='//':
    print(a//b)

elif operacao == '**':
    print(a**b)

elif operacao == '%':
    print(a%b)


