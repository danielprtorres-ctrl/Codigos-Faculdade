import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


def conectar():
    banco = sqlite3.connect("dados_alunos.db")
    cursor = banco.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            matricula TEXT PRIMARY KEY,
            nome TEXT,
            nota1 REAL,
            nota2 REAL,
            media REAL,
            situacao TEXT
        )
    """)

    banco.commit()
    banco.close()


def validar():
    matricula = entrada_matricula.get().strip()
    nome = entrada_nome.get().strip()

    nota1 = entrada_nota1.get().replace(",", ".").strip()
    nota2 = entrada_nota2.get().replace(",", ".").strip()

    if matricula == "" or nome == "" or nota1 == "" or nota2 == "":
        messagebox.showwarning("Aviso", "Complete todos os campos.")
        return

    if not matricula.isnumeric():
        messagebox.showerror("Erro", "Digite apenas números na matrícula.")
        return

    try:
        nota1 = float(nota1)
        nota2 = float(nota2)

    except:
        messagebox.showerror("Erro", "Notas inválidas.")
        return

    if nota1 > 10 or nota2 > 10:
        messagebox.showerror("Erro", "A nota máxima é 10.")
        return

    if nota1 < 0 or nota2 < 0:
        messagebox.showerror("Erro", "Notas negativas não são permitidas.")
        return

    return matricula, nome, nota1, nota2


def gerar_media():
    dados = validar()

    if not dados:
        return

    matricula, nome, nota1, nota2 = dados

    media = (nota1 + nota2) / 2

    if media >= 6:
        situacao = "Aprovado"

    elif media >= 4:
        situacao = "Recuperacao"

    else:
        situacao = "Reprovado"

    resultado_media.config(text=f"{media:.2f}")
    resultado_situacao.config(text=situacao)

    return media, situacao


def salvar():
    dados = validar()

    if dados is None:
        return

    matricula, nome, nota1, nota2 = dados

    media = (nota1 + nota2) / 2

    if media >= 6:
        situacao = "Aprovado"

    elif media >= 4:
        situacao = "Recuperacao"

    else:
        situacao = "Reprovado"

    try:
        banco = sqlite3.connect("dados_alunos.db")
        cursor = banco.cursor()

        cursor.execute("""
            INSERT INTO alunos VALUES (?, ?, ?, ?, ?, ?)
        """, (matricula, nome, nota1, nota2, media, situacao))

        banco.commit()
        banco.close()

        messagebox.showinfo("Sucesso", "Cadastro realizado.")

        resultado_media.config(text=f"{media:.2f}")
        resultado_situacao.config(text=situacao)

        atualizar_tabela()
        limpar()

    except sqlite3.IntegrityError:
        messagebox.showerror("Erro", "Essa matrícula já existe.")


def atualizar_tabela():

    for linha in tabela.get_children():
        tabela.delete(linha)

    banco = sqlite3.connect("dados_alunos.db")
    cursor = banco.cursor()

    cursor.execute("SELECT * FROM alunos ORDER BY nome")

    dados = cursor.fetchall()

    banco.close()

    for aluno in dados:
        tabela.insert("", tk.END, values=aluno)


def limpar():
    entrada_matricula.delete(0, tk.END)
    entrada_nome.delete(0, tk.END)
    entrada_nota1.delete(0, tk.END)
    entrada_nota2.delete(0, tk.END)

    resultado_media.config(text="---")
    resultado_situacao.config(text="---")


def fechar():
    confirmar = messagebox.askyesno(
        "Encerrar",
        "Tem certeza que deseja sair?"
    )

    if confirmar == True:
        janela.destroy()


conectar()

janela = tk.Tk()
janela.title("Controle Escolar")
janela.geometry("920x580")
janela.config(bg="#f4f6f7")

titulo = tk.Label(
    janela,
    text="controle de notas escolares",
    font=("Verdana", 20, "bold"),
    bg="#f4f6f7",
    fg="#1f2d3d"
)

titulo.pack(pady=20)

frame_campos = tk.Frame(
    janela,
    bg="#f4f6f7"
)

frame_campos.pack()


tk.Label(
    frame_campos,
    text="matricula",
    bg="#f4f6f7"
).grid(row=0, column=0, padx=8, pady=10)

entrada_matricula = tk.Entry(frame_campos, width=20)
entrada_matricula.grid(row=0, column=1)


tk.Label(
    frame_campos,
    text="nome do aluno",
    bg="#f4f6f7"
).grid(row=0, column=2, padx=8)

entrada_nome = tk.Entry(frame_campos, width=35)
entrada_nome.grid(row=0, column=3)


tk.Label(
    frame_campos,
    text="1° nota",
    bg="#f4f6f7"
).grid(row=1, column=0, padx=8)

entrada_nota1 = tk.Entry(frame_campos, width=20)
entrada_nota1.grid(row=1, column=1)


tk.Label(
    frame_campos,
    text="2° nota",
    bg="#f4f6f7"
).grid(row=1, column=2)

entrada_nota2 = tk.Entry(frame_campos, width=20)
entrada_nota2.grid(row=1, column=3)


frame_botoes = tk.Frame(
    janela,
    bg="#f4f6f7"
)

frame_botoes.pack(pady=12)

btn_media = tk.Button(
    frame_botoes,
    text="gerar média",
    bg="#2471a3",
    fg="white",
    width=16,
    relief="flat",
    command=gerar_media
)

btn_media.grid(row=0, column=0, padx=10)


btn_salvar = tk.Button(
    frame_botoes,
    text="salvar aluno",
    bg="#239b56",
    fg="white",
    width=16,
    relief="flat",
    command=salvar
)

btn_salvar.grid(row=0, column=1, padx=10)


frame_resultados = tk.Frame(
    janela,
    bg="#f4f6f7"
)

frame_resultados.pack(pady=10)

tk.Label(
    frame_resultados,
    text="Média:",
    font=("Arial", 11, "bold"),
    bg="#f4f6f7"
).grid(row=0, column=0, padx=5)

resultado_media = tk.Label(
    frame_resultados,
    text="---",
    font=("Arial", 11, "bold"),
    bg="#f4f6f7",
    fg="#1f2d3d"
)

resultado_media.grid(row=0, column=1, padx=5)


tk.Label(
    frame_resultados,
    text="Situação:",
    font=("Arial", 11, "bold"),
    bg="#f4f6f7"
).grid(row=0, column=2, padx=12)

resultado_situacao = tk.Label(
    frame_resultados,
    text="---",
    font=("Arial", 11, "bold"),
    bg="#f4f6f7",
    fg="#1f2d3d"
)

resultado_situacao.grid(row=0, column=3)


frame_tabela = tk.Frame(janela)
frame_tabela.pack(pady=18)

colunas = (
    "matricula",
    "nome",
    "nota1",
    "nota2",
    "media",
    "situacao"
)

tabela = ttk.Treeview(
    frame_tabela,
    columns=colunas,
    show="headings",
    height=9
)

for coluna in colunas:
    tabela.heading(coluna, text=coluna)

tabela.column("matricula", width=100, anchor="center")
tabela.column("nome", width=250, anchor="center")
tabela.column("nota1", width=90, anchor="center")
tabela.column("nota2", width=90, anchor="center")
tabela.column("media", width=90, anchor="center")
tabela.column("situacao", width=120, anchor="center")

tabela.pack()


frame_inferior = tk.Frame(
    janela,
    bg="#f4f6f7"
)

frame_inferior.pack(pady=15)

btn_consultar = tk.Button(
    frame_inferior,
    text="mostrar alunos",
    bg="#34495e",
    fg="white",
    width=18,
    relief="flat",
    command=atualizar_tabela
)

btn_consultar.grid(row=0, column=0, padx=10)


btn_limpar = tk.Button(
    frame_inferior,
    text="limpar",
    bg="#7b7d7d",
    fg="white",
    width=18,
    relief="flat",
    command=limpar
)

btn_limpar.grid(row=0, column=1, padx=10)


btn_sair = tk.Button(
    frame_inferior,
    text="fechar sistema",
    bg="#b03a2e",
    fg="white",
    width=18,
    relief="flat",
    command=fechar
)

btn_sair.grid(row=0, column=2, padx=10)

atualizar_tabela()

janela.mainloop()
