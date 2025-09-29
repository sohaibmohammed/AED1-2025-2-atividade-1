from Produto import Produto

class Desktop(Produto):
    def __init__(self, modelo, cor, preco, categoria, potenciaDaFonte):
        super().__init__(modelo, cor, preco, categoria)
        self._potenciaDaFonte = potenciaDaFonte  # Atributo fracamente privado

    def getInformacoes(self):
        informacoes = super().getInformacoes()
        return f"{informacoes}\nPotência da Fonte: {self._potenciaDaFonte}"

    # Getter e Setter para potenciaDaFonte
    def get_potenciaDaFonte(self):
        return self._potenciaDaFonte

    def set_potenciaDaFonte(self, potencia):
        self._potenciaDaFonte = potencia

    def cadastrar(self):
        print("Desktop cadastrado com sucesso!")

