from abc import ABC, abstractmethod
 
class Livro:
    def __init__(self, titulo, autor, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade = quantidade
 
    def get_quantidade(self):
        return self.__quantidade
 
    def emprestar(self):
        if self.__quantidade > 0:
            self.__quantidade -= 1
            print(f"'{self.titulo}' emprestado. Restam {self.__quantidade}.")
        else:
            print(f"'{self.titulo}' indisponível no momento.")
 
    def devolver(self):
        self.__quantidade += 1
        print(f"'{self.titulo}' devolvido. Agora há {self.__quantidade}.")
 
class UsuarioBiblioteca(ABC):
    def __init__(self, nome):
        self.nome = nome
 
    @abstractmethod
    def consultar_limite_emprestimos(self):
        pass
 
class Aluno(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 3
 
class Professor(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 10
 
livro = Livro("O Senhor dos Ladrões", "Cornelia Funke", 1)
livro.emprestar()
livro.emprestar()                  # indisponível
livro.devolver()
for u in [Aluno("Pedro"), Professor("Marcos")]:
    print(f"{u.nome} pode pegar até {u.consultar_limite_emprestimos()} livros.")