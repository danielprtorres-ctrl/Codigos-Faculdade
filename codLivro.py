import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
conexao = sqlite3.connect("Biblioteca.db")
cursor = conexao.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS livros(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT
)
""")
conexao.commit()
def cadastrar_livro():
    nome = entrada_livro.get()
    if nome == "":
        messagebox.showerror(
            "Erro!".
            "Digite o nome do Livro"
            )
     return
    cursor.execute("""
    INSERT INTO livros(nome) VALUES(?)
    """,(nome,))
    conexao.commit()
    entrada_livro.delete(0,tk.END)
    listar_livro()
def listar_livro():
    for item in tabela.get_children():
        tabela.delete(item)
    cursor.execute("""
    SELECT * FROM livros
    """)
    dados = cursor.fetchall()
    for livro in dados:
        tabela.insert(
            "",tk.END,
            VALUES = livro
            )
def selecionar_livro(event):
    item = tabela.focus()
    if item == "":
        return
    dados = tabela.item(item)
    id_livro = dados["values"][0]
    entrada_id.delete(0,tk.END)
    entrada_id.insert(0,tk.END)
def emprestar():
    livro_id = entrada_id.get()
    aluno = entrada_aluno.get()
    if livro_id == "" or aluno =="":
        messagebox.showerror("Erro","Preencha os campos")
        return
    cursor.execute("""
    INSERT INTO emprestimos(
    livro_id,
    aluno
    )VALUES (?,?)""",(livro_id,aluno))
    conexao.commit()
    entrada_aluno.delete(0,tk.END)
    messagebox.showinfo("Sucesso","Empréstimo Realizado")
def listar_emprestimos():
    item = tabela.focus()
    if item == "":
        return
    dados = tabela.item(item)
    id_livro = dados["VALUES"][0]
    janela = tk.Toplevel()
    janela.title("Empréstimos")
    janela.geometry("400x300")
    lista = tk.Listbox(janela,font=("arial",12))
    lista.pack(
        fill = "both",
        expand=True,
        padx=10,
        pady=10)
    cursor.execute("""
    SELECT aluno FROM emprestimo WHERE livro_id = ?""",(id_livro,))
    emprestimos = cursor.fetchall()
    for emprestimo in emprestimos:
        lista.insert(tk.END,emprestimo[0])
def excluir_livro():
    iten = tabela.focus()
    if item =="":
        return
    dados = tabela.item(item)
    id_livro = dados["VALUES"][0]
    cursor.execute("""
    DELETE FROM emprestimos WHERE livro_id = ?""",(id_livro,))
    cursor.execute("""
    DELETE FROM livros WHERE id = ?""",(id_livro.))

janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("700x500")
janela.configure(bg="#ecf0f0l")
titulo = tk.Label(janela,text="Sistema de Biblioteca",font=("arial",20,"bold"),bg="#ecf0f1",fg="2c3e50")
titulo.pack(pady=15)
framel = tk.Frame(janela,bg"ecf0f1")
Framel.pack(pady=10)
tk.Label((frame1, text="livro", bg="#ecf0f1").grid(row=0, column=0)
entrada_livro = tk.Entry(frame1, width=30)
entrada_livro.grid(row=0, column=1, padx=5)

botao_cadastrar = tk.Button(
    frame1,
    text="cadastrar",
    bg="#3498db",
    fg="white",
    command=cadastrar_livro,
)
botao_cadastrar.grid(row=0, column=2, padx=5)

tabela = ttk.Treeview(janela, columns=("id", "nome"), show="headings", height=10)
tabela.heading("id", text="id")
tabela.heading("nome", text="livro")
tabela.column("id", width=80)
tabela.column("nome", width=400)
tabela.pack(padx=20, pady=15)
tabela.bind("<ButtonRelease-1>", selecionar_livro)

frame2 = tk.Frame(janela, bg="#ecf0f1")
frame2.pack(pady=10)

tk.Label(frame2, text="id", bg="#ecf0f1").grid(row=0, column=0)
entrada_id = tk.Entry(frame2, width=10)
entrada_id.grid(row=0, column=1, padx=5)

tk.Label(frame2, text="aluno", bg="#ecf0f1").grid(row=0, column=2)
entrada_aluno = tk.Entry(frame2, width=25)
entrada_aluno.grid(row=0, column=3, padx=5)

botao_emprestar = tk.Button(
    frame2, text="emprestar", bg="#27ae60", fg="white", command=emprestar
)
botao_emprestar.grid(row=0, column=4, padx=5)

frame3 = tk.Frame(janela, bg="#ecf0f1")
frame3.pack(pady=20)

botao_listar = tk.Button(
    frame3,
    text="listar empréstimos",
    bg="#34495e",
    fg="white",
    width=20,
    command=listar_emprestimos,
)
botao_listar.grid(row=0, column=0, padx=10)

botao_excluir = tk.Button(
    frame3,
    text="excluir livro",
    bg="#c0392b",
    fg="white",
    width=20,
    command=excluir_livro,
)
botao_excluir.grid(row=0, column=1, padx=10)

listar_livros()
janela.mainloop()



    
