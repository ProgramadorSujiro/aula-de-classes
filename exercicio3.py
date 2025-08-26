class Conta:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def depositar(self, valor):
        self.saldo += valor
        print(f'Seu saldo é: {self.saldo}')


conta1 = Conta('Menor Zica')
while True:
    pergunta = float(input(f'{conta1.titular} \n 'Digite [1] para depositar e [2] para sacar))
    if pergunta == 1:
        conta1.depositar(pergunta)
        
        





        