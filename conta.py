print("\n===== 2 - Conta Bancária =====")
 
class ContaBancaria:
    def __init__(self, cliente, saldo=0):
        self.cliente = cliente
        self.__saldo = saldo
 
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado.")
        else:
            print("Erro: valor de depósito inválido.")
 
    def saque(self, valor):
        if valor > self.__saldo:
            print("Erro: saldo insuficiente.")
        elif valor <= 0:
            print("Erro: valor de saque inválido.")
        else:
            self.__saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado.")
 
    def consultar_saldo(self):
        return self.__saldo
 
conta = ContaBancaria("Jeovane", 100)
conta.depositar(50)
conta.saque(500)                   # bloqueado
conta.saque(30)
print(f"Saldo: R$ {conta.consultar_saldo():.2f}")