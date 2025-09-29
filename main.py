# import sys
from PyQt5.QtWidgets import *

from Produto import Produto
# from abc import ABC, abstractmethod
from Categoria import Categoria
from Desktop import Desktop
from Notebook import Notebook


import tkinter as tk
from tkinter import messagebox

class CadastroProduto:
    def __init__(self, root):
        self.root = root
        self.root.title("Cadastro de Produtos")

        self.categorias = [
            Categoria(1, "Computadores"),
            Categoria(2, "Portáteis")
        ]

        self.modelos = ["Modelo A", "Modelo B", "Modelo C"]
        self.cores = ["Preto", "Branco", "Cinza"]
        
        self.create_widgets()

    def create_widgets(self):
        self.label_categoria = tk.Label(self.root, text="Categoria:")
        self.label_categoria.grid(row=0, column=0)

        self.categoria_combo = tk.StringVar()
        self.combo_categoria = tk.OptionMenu(self.root, self.categoria_combo, *[cat.nome for cat in self.categorias])
        self.combo_categoria.grid(row=0, column=1)

        self.label_modelo = tk.Label(self.root, text="Modelo:")
        self.label_modelo.grid(row=1, column=0)

        self.modelo_combo = tk.StringVar()
        self.combo_modelo = tk.OptionMenu(self.root, self.modelo_combo, *self.modelos)
        self.combo_modelo.grid(row=1, column=1)

        self.label_cor = tk.Label(self.root, text="Cor:")
        self.label_cor.grid(row=2, column=0)

        self.cor_combo = tk.StringVar()
        self.combo_cor = tk.OptionMenu(self.root, self.cor_combo, *self.cores)
        self.combo_cor.grid(row=2, column=1)

        self.label_preco = tk.Label(self.root, text="Preço:")
        self.label_preco.grid(row=3, column=0)

        self.entry_preco = tk.Entry(self.root)
        self.entry_preco.grid(row=3, column=1)

        self.label_potencia = tk.Label(self.root, text="Potência (Desktop):")
        self.label_potencia.grid(row=4, column=0)

        self.entry_potencia = tk.Entry(self.root)
        self.entry_potencia.grid(row=4, column=1)

        self.label_bateria = tk.Label(self.root, text="Tempo de Bateria (Notebook):")
        self.label_bateria.grid(row=5, column=0)

        self.entry_bateria = tk.Entry(self.root)
        self.entry_bateria.grid(row=5, column=1)

        self.button_cadastrar = tk.Button(self.root, text="Cadastrar Produto", command=self.cadastrar_produto)
        self.button_cadastrar.grid(row=6, column=0, columnspan=2)

    def cadastrar_produto(self):
        categoria_selecionada = self.categoria_combo.get()
        modelo = self.modelo_combo.get()
        cor = self.cor_combo.get()
        preco = self.entry_preco.get()

        if categoria_selecionada == "Computadores":
            potencia = self.entry_potencia.get()
            categoria = next(cat for cat in self.categorias if cat.nome == "Computadores")
            produto = Desktop(modelo, cor, preco, categoria, potencia)
            produto.cadastrar()

        elif categoria_selecionada == "Portáteis":
            bateria = self.entry_bateria.get()
            categoria = next(cat for cat in self.categorias if cat.nome == "Portáteis")
            produto = Notebook(modelo, cor, preco, categoria, bateria)
            produto.cadastrar()

        messagebox.showinfo("Cadastro", "Produto cadastrado com sucesso!")

if __name__ == "__main__":
    root = tk.Tk()
    app = CadastroProduto(root)
    root.mainloop()
