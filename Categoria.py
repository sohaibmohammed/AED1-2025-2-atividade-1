class Categoria:
    def __init__(self, id_categoria, nome_categoria):
        self.id = id_categoria
        self.nome = nome_categoria

    def __str__(self):
        return f"{self.id} - {self.nome}"