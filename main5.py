class usuario:
    def __init__(self, usuario, senha):
        self.usuario = usuario
        self.__senha = senha

    
    def alterar_senha(self, nova_senha):
        self.__senha = nova_senha
        if len(nova_senha)  > 8:
            print("ERROR!!!")
    
            print("Crie uma senha com apenas oito caracteres")

    def login(self):
        login_usuario = input("digite seu usuario: ")
        login_senha = input("digite sua senha: ")
        if login_senha != self.__senha or login_usuario != self.usuario:
            print("Login ou senha errada, tente novamente")
        else:
            print(f"bem vindo {self.usuario}")
            
                              
user = usuario("carlos", "90902318")
user.alterar_senha("90987600")
user.login()