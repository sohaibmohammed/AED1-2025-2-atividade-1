from Produto import Produto

class Notebook(Produto):
    def __init__(self, modelo, cor, preco, categoria, tempoDeBateria):
        super().__init__(modelo, cor, preco, categoria)
        self.__tempoDeBateria = tempoDeBateria  # Atributo fortemente privado

    def getInformacoes(self):
        informacoes = super().getInformacoes()
        return f"{informacoes}\nTempo de Bateria: {self.__tempoDeBateria}"

    # Getter e Setter para tempoDeBateria
    def get_tempoDeBateria(self):
        return self.__tempoDeBateria

    def set_tempoDeBateria(self, tempo):
        self.__tempoDeBateria = tempo

    def cadastrar(self):
        print("Notebook cadastrado com sucesso!")