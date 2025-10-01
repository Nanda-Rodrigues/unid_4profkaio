class Restaurante:
    def __init__(self, nome):
        self.nome = nome
        self.numClientesServidos = 0  # valor padrão 0

    def get_numClientesServidos(self):
        return self.numClientesServidos

    def set_numClientesServidos(self, valor):
        if valor >= 0:
            self.numClientesServidos = valor
            print(f"Número de clientes atendidos atualizado para: {self.numClientesServidos}")
        else:
            print("Valor inválido!")

    def incrementa_numClientesServidos(self, valor=1):
        if valor > 0:
            self.set_numClientesServidos(self.get_numClientesServidos() + valor)
        else:
            print("O incremento deve ser positivo.")


# ------------ Testando a classe Restaurante ------------
restaurante = Restaurante("Sabor da Casa")

print("Clientes atendidos:", restaurante.get_numClientesServidos)

restaurante.set_numClientesServidos(10)
restaurante.incrementa_numClientesServidos(5)
restaurante.incrementa_numClientesServidos()
