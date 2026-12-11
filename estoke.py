class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.__preco = 0
        self.__quantidade = 0
        self.set_preco(preco)
        if quantidade >= 0:
            self.__quantidade = quantidade
        else:
            print("Erro: quantidade não pode ser negativa.")
 
    def set_preco(self, novo_preco):
        if novo_preco < 0:
            print("Erro: preço não pode ser negativo.")
        else:
            self.__preco = novo_preco
 
    def adicionar(self, qtd):
        if qtd > 0:
            self.__quantidade += qtd
        else:
            print("Erro: quantidade inválida.")
 
    def remover(self, qtd):
        if qtd > self.__quantidade:
            print("Erro: estoque insuficiente (ficaria negativo).")
        elif qtd <= 0:
            print("Erro: quantidade inválida.")
        else:
            self.__quantidade -= qtd
 
    def exibir_dados(self):
        print(f"Produto: {self.nome} | Preço: R$ {self.__preco:.2f} | Quantidade: {self.__quantidade}")
 
prod = Produto("Caderno", 15.0, 10)
prod.adicionar(5)
prod.remover(20)                   
prod.remover(3)
prod.set_preco(-2)                 
prod.exibir_dados()
 