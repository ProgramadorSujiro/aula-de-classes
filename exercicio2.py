class Dados:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def exibir(self):
        print('\033[34m')
        print(f'O senhor {self.nome}, com {self.idade} anos de idade, é um profissional dedicado e respeitado em sua área de atuação. Ao longo dos anos, construiu uma trajetória marcada pelo compromisso, responsabilidade e ética."')
        print('\033[0m')

nome1 = Dados('Gb dU gRaU', 50)

nome1.exibir()
    