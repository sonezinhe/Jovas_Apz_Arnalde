class Usuario:
    def __init__(self, nome_usuario, senha):
        self.nome_usuario = nome_usuario
        self.__senha = senha
 
    def alterar_senha(self, senha_atual, nova_senha):
        if senha_atual != self.__senha:
            print("login ou senha errada, tente novamente.")
        elif len(nova_senha) < 8:
            print("Erro: a nova senha precisa ter pelo menos 8 caracteres.")
        else:
            self.__senha = nova_senha
            print("Senha alterada com sucesso!")
 
    def verificar_senha(self, senha_informada):
        if senha_informada == self.__senha:
            return "Login realizado com sucesso!"
        return "login ou senha errada, tente novamente."
 
user = Usuario("kaylani", "senha123")
print(user.verificar_senha("errada"))
print(user.verificar_senha("senha123"))
user.alterar_senha("senha123", "abc")          # curta demais
user.alterar_senha("senha123", "novaSenha2026")