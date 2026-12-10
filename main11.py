from abc import ABC, abstractmethod


class Livro:
    def __init__(self, titulo, autor, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade = quantidade

    @property
    def quantidade(self):
        return self.__quantidade

    def emprestar(self):
        if self.__quantidade <= 0:
            print(f"'{self.titulo}' está indisponível.")
            return False
        self.__quantidade -= 1
        return True

    def devolver(self):
        self.__quantidade += 1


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
        return 5


# Teste
livro = Livro("Dom Casmurro", "Machado de Assis", 1)
aluno = Aluno("Arthur")
prof = Professor("Marcos")

print(livro.emprestar())   
print(livro.emprestar()) 
livro.devolver()
print(livro.quantidade)    

print(aluno.consultar_limite_emprestimos())  
print(prof.consultar_limite_emprestimos())   