class Conta:
    def __init__(self, titular, numero, saldo):
        self.titular = titular
        self.numero = numero
        self.saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, saldo):
        if saldo < 0:
            raise ValueError("O saldo nao pode ser negativo")
        self._saldo = saldo

    def saque(self, valor):
        if valor <= 0:
            print("Erro: o valor do saque deve ser maior que zero")
        elif self.saldo >= valor:
            self.saldo -= valor
            print("Saque realizado com sucesso")
        else:
            print("Erro, saldo insuficiente")

    def deposita(self, valor):
        if valor <= 0:
            print("Erro: o valor do deposito deve ser maior que zero")
        else:
            self.saldo += valor

    def extrato(self):
        print("Cliente:", self.titular, "Saldo Atual:", self.saldo)
