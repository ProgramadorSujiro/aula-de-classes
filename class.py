class Cubo:
    def __init__(self, valor):
        self.x = valor
        print('Metódo Execultado')

    def calcularcubo(self):
        cubo = self.x * self.x * self.x
        return f'Cubo Calculando: {cubo}'
    
cubo = Cubo(int(input('Digite um Valor oara saber o cubo: ')))
calculo = cubo.calcularcubo()
print(calculo)

