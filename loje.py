from abc import ABC, abstractmethod
 
class ProdutoLoja:   # no seu arquivo pode chamar só "Produto"
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco
        self.__estoque = estoque
 
    def get_preco(self):
        return self.__preco
 
    def get_estoque(self):
        return self.__estoque
 
    def adicionar_estoque(self, qtd):
        if qtd > 0:
            self.__estoque += qtd
 
    def remover_estoque(self, qtd):
        if qtd <= self.__estoque:
            self.__estoque -= qtd
            return True
        print(f"Erro: estoque insuficiente de {self.nome}.")
        return False
 
class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, valor):
        pass
 
class CartaoCredito(MetodoPagamento):
    def pagar(self, valor):
        return f"Pago R$ {valor:.2f} no cartão de crédito."
 
class Pix(MetodoPagamento):
    def pagar(self, valor):
        return f"Pago R$ {valor:.2f} via Pix."
 
class Boleto(MetodoPagamento):
    def pagar(self, valor):
        return f"Boleto de R$ {valor:.2f} gerado."
 
class Compra:
    def __init__(self, produto, quantidade, metodo_pagamento):
        self.produto = produto
        self.quantidade = quantidade
        self.metodo_pagamento = metodo_pagamento
 
    def finalizar(self):
        if self.produto.remover_estoque(self.quantidade):
            total = self.produto.get_preco() * self.quantidade
            print(self.metodo_pagamento.pagar(total))
        else:
            print("Compra cancelada.")
 
fone = ProdutoLoja("Fone", 100.0, 5)
Compra(fone, 2, Pix()).finalizar()
Compra(fone, 1, CartaoCredito()).finalizar()
Compra(fone, 10, Boleto()).finalizar()     # estoque insuficiente
print("Estoque restante:", fone.get_estoque())