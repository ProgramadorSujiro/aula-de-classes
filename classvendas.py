class Vendas():
    def __init__(self, nome):
        self.nome = nome
        self.vendas = 0

    def vendeu(self, vendas):
        self.vendas = vendas

    def bateu_a_meta(self, meta):
        if self.vendas >= meta:
            print(f'{self.nome} Bateu a meta vai continuiar no emprego')

        else:
            print(f'{self.nome} Não bateu a meta. Está demitido!!!')


vendedor1 = Vendas('Robinho das vendas')
vendedor1.vendeu(500)
vendedor1.bateu_a_meta(500)


