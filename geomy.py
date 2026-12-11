import math
from abc import ABC, abstractmethod
 
class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self):
        pass
 
class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado
 
    def calcular_area(self):
        return self.lado * self.lado
 
class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
 
    def calcular_area(self):
        return self.base * self.altura
 
class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio
 
    def calcular_area(self):
        return math.pi * self.raio ** 2
 
for forma in [Quadrado(4), Retangulo(5, 3), Circulo(2)]:
    print(f"{type(forma).__name__}: {forma.calcular_area():.2f}")