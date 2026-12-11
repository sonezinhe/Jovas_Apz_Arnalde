print("\n===== 6 - Veículo =====")
 
from abc import ABC, abstractmethod
 
class Veiculo(ABC):
    def ligar(self):
        print("Veículo ligado.")
 
    def desligar(self):
        print("Veículo desligado.")
 
    @abstractmethod
    def mover(self):
        pass
 
class Carro(Veiculo):
    def mover(self):
        print("O carro está andando sobre quatro rodas.")
 
class Moto(Veiculo):
    def mover(self):
        print("A moto está andando sobre duas rodas.")
 
for v in [Carro(), Moto()]:
    v.ligar()
    v.mover()
    v.desligar()