print("===== 1 - Pessoa =====")
 
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = 0
        self.set_idade(idade)    
 
    def get_idade(self):
        return self.__idade
 
    def set_idade(self, nova_idade):
        if nova_idade < 0:
            print("Erro: a idade não pode ser menor que zero.")
        else:
            self.__idade = nova_idade
 
p = Pessoa("Ana", 20)
print("Idade:", p.get_idade())
p.set_idade(-5)                    
p.set_idade(21)
print("Nova idade:", p.get_idade())

# Testa se a idade negativa é bloqueada pelo encapsulamento
p.set_idade(-10)
print("Idade continua:", p.get_idade())

