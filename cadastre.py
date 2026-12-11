print("\n===== 4 - Funcionários =====")
 
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = 0
        if salario >= 0:
            self.__salario = salario
        else:
            print("Erro: salário não pode ser negativo.")
 
    def get_salario(self):
        return self.__salario
 
    def aumentar_salario(self, porcentagem):
        if porcentagem < 0:
            print("Erro: porcentagem inválida.")
        else:
            self.__salario += self.__salario * porcentagem / 100
 
func = Funcionario("Carlos", 2000)
func.aumentar_salario(10)
print(f"Salário com aumento: R$ {func.get_salario():.2f}")