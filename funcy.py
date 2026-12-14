from abc import ABC, abstractmethod
 
class FuncionarioAbstrato(ABC):   # no seu arquivo pode chamar só "Funcionario"
    def __init__(self, nome, matricula, salario_base):
        self.nome = nome
        self.matricula = matricula
        self.salario_base = salario_base
 
    @abstractmethod
    def calcular_salario(self):
        pass
 
class FuncionarioCLT(FuncionarioAbstrato):
    def calcular_salario(self):
        return self.salario_base * 0.90      # 10% de descontos
 
class FuncionarioPJ(FuncionarioAbstrato):
    def calcular_salario(self):
        return self.salario_base * 1.15      # 15% a mais, sem benefícios
 
for f in [FuncionarioCLT("João", "001", 3000), FuncionarioPJ("Bia", "002", 3000)]:
    print(f"{f.nome}: R$ {f.calcular_salario():.2f}")
    