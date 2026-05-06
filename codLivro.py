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
tk.Label(



    
