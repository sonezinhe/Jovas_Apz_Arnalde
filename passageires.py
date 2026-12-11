from abc import ABC, abstractmethod
 
class Transporte(ABC):
    def __init__(self, passageiros):
        self.__passageiros = 0
        self.set_passageiros(passageiros)
 
    def get_passageiros(self):
        return self.__passageiros
 
    def set_passageiros(self, qtd):
        if qtd < 0:
            print("Erro: quantidade de passageiros inválida.")
        else:
            self.__passageiros = qtd
 
    @abstractmethod
    def calcular_tarifa(self):
        pass
 
    @abstractmethod
    def iniciar_viagem(self):
        pass
 
class Onibus(Transporte):
    def calcular_tarifa(self):
        return self.get_passageiros() * 5.50          # preço fixo por pessoa
 
    def iniciar_viagem(self):
        print("Ônibus saindo do terminal.")
 
class Metro(Transporte):
    def calcular_tarifa(self):
        return self.get_passageiros() * 5.00
 
    def iniciar_viagem(self):
        print("Metrô partindo da estação.")
 
class Taxi(Transporte):
    def __init__(self, passageiros, km):
        super().__init__(passageiros)
        self.km = km
 
    def calcular_tarifa(self):
        return 6.00 + self.km * 3.00                  # bandeirada + km rodado
 
    def iniciar_viagem(self):
        print("Táxi a caminho do destino.")
 
for t in [Onibus(40), Metro(100), Taxi(2, 10)]:
    t.iniciar_viagem()
    print(f"Tarifa total: R$ {t.calcular_tarifa():.2f}")