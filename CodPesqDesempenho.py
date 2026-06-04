import tkinter as tk
from tkinter import messagebox
import sqlite3

# BANCO DE DADOS

conexao = sqlite3.connect("corredores.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS corredores(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    distancia REAL,
    tempo REAL,
    velocidade REAL,
    classificacao TEXT
)
""")

conexao.commit()


# FUNÇÕES

def calcular_velocidade(distancia, tempo):
    return (distancia / 1000) / (tempo / 60)


def verificar_classificacao(velocidade):

    if velocidade < 8:
        return "Lento"

    elif velocidade < 12:
        return "Moderado"

    elif velocidade < 16:
        return "Rapido"

    else:
        return "Elite"


def cadastrar():

    nome = entrada_nome.get()

    try:
        distancia = float(entrada_distancia.get())
        tempo = float(entrada_tempo.get())

    except:
        messagebox.showerror(
            "Erro",
            "Digite valores válidos!"
        )
        return

    if nome == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos!"
        )
        return

    velocidade = calcular_velocidade(distancia, tempo)

    classificacao = verificar_classificacao(velocidade)

    cursor.execute("""
    INSERT INTO corredores(
    nome,
    distancia,
    tempo,
    velocidade,
    classificacao
    )
    VALUES(?,?,?,?,?)
    """, (
        nome,
        distancia,
        tempo,
        velocidade,
        classificacao
    ))

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Corredor cadastrado!"
    )

    limpar_campos()


def listar_todos():

    lista.delete(0, tk.END)

    cursor.execute("""
    SELECT nome,
    distancia,
    tempo,
    velocidade,
    classificacao
    FROM corredores
    """)

    dados = cursor.fetchall()

    lento = 0
    moderado = 0
    rapido = 0
    elite = 0

    for corredor in dados:

        lista.insert(
            tk.END,
            f"{corredor[0]} | "
            f"Distância: {corredor[1]}m | "
            f"Tempo: {corredor[2]} min | "
            f"Velocidade: {corredor[3]:.2f} km/h | "
            f"{corredor[4]}"
        )

        if corredor[4] == "Lento":
            lento += 1

        elif corredor[4] == "Moderado":
            moderado += 1

        elif corredor[4] == "Rapido":
            rapido += 1

        else:
            elite += 1

    lista.insert(tk.END, " ")
    lista.insert(
        tk.END,
        f"Lentos: {lento} | "
        f"Moderados: {moderado} | "
        f"Rápidos: {rapido} | "
        f"Elite: {elite}"
    )


def limpar_campos():

    entrada_nome.delete(0, tk.END)
    entrada_distancia.delete(0, tk.END)
    entrada_tempo.delete(0, tk.END)


def limpar_lista():
    lista.delete(0, tk.END)


# INTERFACE

janela = tk.Tk()

janela.title("Pesquisa de Corredores")
janela.geometry("700x550")


tk.Label(
    janela,
    text="Nome do Corredor"
).pack()

entrada_nome = tk.Entry(janela)
entrada_nome.pack()


tk.Label(
    janela,
    text="Distância Percorrida (m)"
).pack()

entrada_distancia = tk.Entry(janela)
entrada_distancia.pack()


tk.Label(
    janela,
    text="Tempo Gasto (min)"
).pack()

entrada_tempo = tk.Entry(janela)
entrada_tempo.pack()


tk.Button(
    janela,
    text="Cadastrar Corredor",
    command=cadastrar
).pack(pady=5)


tk.Button(
    janela,
    text="Mostrar Corredores",
    command=listar_todos
).pack(pady=5)


tk.Button(
    janela,
    text="Limpar Lista",
    command=limpar_lista
).pack(pady=5)


lista = tk.Listbox(
    janela,
    width=100
)

lista.pack(pady=10)

janela.mainloop()

conexao.close()
