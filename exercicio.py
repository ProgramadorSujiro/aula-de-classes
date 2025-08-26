print('\033[1m')

vendedor = str(input('Qual nome do vendedor? '))
print()
registro_de_venda = int(input('Qual valor das vendas? '))
print()
meta = 500

if registro_de_venda >= meta:
    print('\033[91;1m')
    print(f'O vendedor {vendedor} bateu a meta')
    print('\033[0m')
else:
    print('\033[31m')
    print(f'Infelizmente {vendedor}  será demitido seu merdinha')
    print('\033[0m')

    