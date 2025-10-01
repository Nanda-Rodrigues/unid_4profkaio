class Conta:
    def __init__(self, numero, titular, saldo=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    def consultar_saldo(self):
        return f"Saldo da conta {self.numero}: R$ {self.saldo:.2f}"

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
        else:
            print("Valor de depósito inválido!")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado!")
        else:
            print("Saldo insuficiente!")

    def transferir(self, valor, conta_destino):
        if valor <= self.saldo:
            self.saldo -= valor
            conta_destino.depositar(valor)
            print(f"Transferência de R$ {valor:.2f} realizada para {conta_destino.titular}")
        else:
            print("Saldo insuficiente para transferência!")


class ContaPoupanca(Conta):
    def __init__(self, numero, titular, saldo=0, rendimento=0.03):
        super().__init__(numero, titular, saldo)
        self.rendimento = rendimento

    def aplicar_rendimento(self):
        self.saldo += self.saldo * self.rendimento
        print(f"Rendimento aplicado! Novo saldo: R$ {self.saldo:.2f}")


class ContaCorrente(Conta):
    def __init__(self, numero, titular, saldo=0, tarifa=10):
        super().__init__(numero, titular, saldo)
        self.tarifa = tarifa

    def descontar_tarifa(self):
        self.saldo -= self.tarifa
        print(f"Tarifa de R$ {self.tarifa:.2f} descontada. Saldo atual: R$ {self.saldo:.2f}")


class ContaEspecial(ContaCorrente):
    def __init__(self, numero, titular, saldo=0, tarifa=10, limite=500):
        super().__init__(numero, titular, saldo, tarifa)
        self.limite = limite

    def sacar(self, valor):
        if valor <= self.saldo + self.limite:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado (usando cheque especial se necessário).")
        else:
            print("Saldo e limite insuficientes!")

    def transferir(self, valor, conta_destino):
        if valor <= self.saldo + self.limite:
            self.saldo -= valor
            conta_destino.depositar(valor)
            print(f"Transferência de R$ {valor:.2f} realizada (usando cheque especial se necessário).")
        else:
            print("Saldo e limite insuficientes!")


# ------------ Testando as classes ------------
conta1 = ContaPoupanca(1, "Maria", 1000)
conta2 = ContaCorrente(2, "João", 500)
conta3 = ContaEspecial(3, "Ana", 200, limite=1000)

print(conta1.consultar_saldo())
conta1.aplicar_rendimento()

print(conta2.consultar_saldo())
conta2.descontar_tarifa()

print(conta3.consultar_saldo())
conta3.sacar(1100)  # usando cheque especial
conta3.transferir(200,conta1)
