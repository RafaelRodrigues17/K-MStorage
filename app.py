import tkinter as tk
from tkinter import messagebox, ttk, PhotoImage
from PIL import Image, ImageTk
import subprocess
import sys
from database import *

# Interface de Início
class InterfaceInicio:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("K&M Storage")
        self.janela.geometry("1150x650")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#38b6ff")

        try:
            self.janela.iconphoto(False, PhotoImage(file="icon.png"))
        except:
            pass

        self.criar_widgets()

    def criar_widgets(self):
        # Título superior
        titulo = tk.Label(
            self.janela, text="Seja Bem-vindo ao nosso APP, faça login ou seu cadastro",
            bg="#38b6ff", fg="white", font=("Arial", 15, "bold")
        )
        titulo.pack(pady=10)

        # Imagem central da logo
        try:
            logo_img = Image.open("logo.png").resize((180, 180))
            logo_tk = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(self.janela, image=logo_tk, bg="#38b6ff")
            logo_label.place(relx=0.5, rely=0.22, anchor="center")
            self.janela.logo_tk = logo_tk  # Manter referência
        except:
            pass

        # Imagem da empilhadeira (à esquerda)
        try:
            img = Image.open("estoque.png")
            img_tk = ImageTk.PhotoImage(img)
            imagem_label = tk.Label(self.janela, image=img_tk, bg="#38b6ff")
            imagem_label.place(x=50, y=200)
            self.janela.img_tk = img_tk  # Manter referência
        except:
            pass

        # Botão LOGIN
        botao_login = tk.Button(
            self.janela, text="LOGIN", command=self.abrir_login,
            bg="#1b4b5a", fg="white", font=("Arial", 14, "bold"),
            width=20, height=2
        )
        botao_login.place(relx=0.5, rely=0.48, anchor="center")

        # Texto "OU SE AINDA..."
        texto_ou = tk.Label(
            self.janela, text="OU SE AINDA NÃO\nTIVER UMA CONTA:",
            bg="#38b6ff", fg="white", font=("Arial", 10, "bold")
        )
        texto_ou.place(relx=0.5, rely=0.58, anchor="center")

        # Botão CADASTRAR-SE
        botao_cadastrar = tk.Button(
            self.janela, text="CADASTRAR-SE", command=self.abrir_cadastro,
            bg="#b91c1c", fg="white", font=("Arial", 14, "bold"),
            width=20, height=2
        )
        botao_cadastrar.place(relx=0.5, rely=0.68, anchor="center")

        # Caixa do lado direito (desenvolvedores)
        frame_desenvolvedores = tk.Frame(self.janela, bg="#f97316", width=250, height=150)
        frame_desenvolvedores.place(x=780, y=220)

        texto_desenvolvedores = tk.Label(
            frame_desenvolvedores,
            text="App desenvolvido por:\n\n- João Kolling\n- Rafael Rodrigues",
            bg="#f97316", fg="white", font=("Arial", 11, "bold"), justify="left"
        )
        texto_desenvolvedores.pack(padx=15, pady=15)

        # Rodapé
        rodape = tk.Label(
            self.janela,
            text="K&M Interprises 2025, todos os direitos reservados",
            bg="#38b6ff", fg="white", font=("Arial", 9)
        )
        rodape.pack(side="bottom", anchor="se", padx=10, pady=10)

    def abrir_login(self):
        self.janela.destroy()
        InterfaceLogin()

    def abrir_cadastro(self):
        self.janela.destroy()
        InterfaceCadastro()

    def iniciar(self):
        self.janela.mainloop()

# Interface de Login
class InterfaceLogin:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("K&M Storage")
        self.janela.geometry("1080x600")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#38b6ff")

        try:
            self.janela.iconphoto(False, PhotoImage(file="icon.png"))
        except:
            pass

        self.criar_widgets()
        self.janela.mainloop()

    def criar_widgets(self):
        # Logo
        try:
            logo = PhotoImage(file="logo.png")
            tk.Label(self.janela, image=logo, bg="#38b6ff").place(x=446, y=6)
            self.janela.logo = logo  # Manter referência
        except:
            tk.Label(self.janela, text="K&M STORAGE", font=("Arial", 24, "bold"), 
                    bg="#38b6ff", fg="white").pack(pady=10)

        # Texto lateral
        texto = "\n\n\n\nQue bom te ver de novo\npor aqui!"
        tk.Label(self.janela, text=texto, font=("Arial", 16, "bold"),
                bg="#38b6ff", fg="white", justify="left").place(x=30, y=140)

        # Caixa de login
        frame = tk.Frame(self.janela, bg="white", padx=25, pady=20)
        frame.place(x=330, y=200)

        tk.Label(frame, text="Login", font=("Arial", 16, "bold"), bg="white", fg="#2c3e50").pack(pady=(0, 10))

        # Campos de login
        self.entry_email = self.criar_entry(frame, "Digite seu E-Mail:")
        self.entry_senha = self.criar_entry(frame, "Digite sua senha:")

        # Botão de login
        tk.Button(frame, text="LOGAR", bg="#1b4f72", fg="white",
                font=("Arial", 12, "bold"), width=30, command=self.realizar_login).pack(pady=(15, 5))

        # Botão Voltar
        tk.Button(self.janela, text="Voltar", bg="#7f8c8d", fg="white",
                font=("Arial", 10), command=self.voltar_para_inicio).place(x=10, y=550)

        # Imagem do pato
        try:
            pato = PhotoImage(file="pato.png")
            tk.Label(self.janela, image=pato, bg="#38b6ff").place(x=750, y=200)
            self.janela.pato = pato  # Manter referência
        except:
            tk.Label(self.janela, text="[imagem do pato aqui]", bg="#38b6ff", fg="white").place(x=700, y=280)

    def criar_entry(self, master, placeholder, show=None):
        entry = tk.Entry(master, width=35, font=("Arial", 12), fg="gray", show=show)
        entry.insert(0, placeholder)
        entry.bind("<FocusIn>", lambda event: self.limpar_placeholder(event, entry, placeholder))
        entry.bind("<FocusOut>", lambda event: self.restaurar_placeholder(event, entry, placeholder))
        entry.pack(pady=8)
        return entry

    def limpar_placeholder(self, event, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black", show="*" if "senha" in placeholder.lower() else "")

    def restaurar_placeholder(self, event, entry, placeholder):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="gray", show="" if "senha" in placeholder.lower() else "")

    def realizar_login(self):
        email = self.entry_email.get()
        senha = self.entry_senha.get()

        if email == "Digite seu E-Mail:" or senha == "Digite sua senha:":
            messagebox.showwarning("Campos obrigatórios", "Preencha todos os campos.")
            return

        try:
            conexao = conectar_banco()
            cursor = conexao.cursor()
            cursor.execute("SELECT nome FROM usuarios WHERE email = ? AND senha = ?", (email, senha))
            usuario = cursor.fetchone()
            conexao.close()

            if usuario:
                messagebox.showinfo("Login realizado", f"Bem-vindo, {usuario[0]}!")
                self.janela.destroy()
                PaginaPrincipal(email)
            else:
                messagebox.showerror("Erro", "E-mail ou senha incorretos. Tente novamente!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao conectar com o banco: {str(e)}")

    def voltar_para_inicio(self):
        self.janela.destroy()
        InterfaceInicio().iniciar()

# Interface de Cadastro
class InterfaceCadastro:
    def __init__(self):
        criar_tabelas()  # Garante que as tabelas existam
        self.janela = tk.Tk()
        self.janela.title("K&M Storage")
        self.janela.geometry("1080x600")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#38b6ff")

        try:
            self.janela.iconphoto(False, PhotoImage(file="icon.png"))
        except:
            pass

        self.criar_widgets()
        self.janela.mainloop()

    def criar_widgets(self):
        # Logo
        try:
            logo = PhotoImage(file="logo.png")
            tk.Label(self.janela, image=logo, bg="#38b6ff").place(x=446, y=6)
            self.janela.logo = logo  # Manter referência
        except:
            tk.Label(self.janela, text="K&M STORAGE", font=("Arial", 24, "bold"), 
                    bg="#38b6ff", fg="white").pack(pady=10)

        # Texto lateral
        texto = (
            "\n\n\n\nVocê está a um passo de\n"
            "acessar o melhor aplicativo\n"
            "de controle de estocagem!\n"
            "Basta cadastrar-se"
        )
        tk.Label(self.janela, text=texto, font=("Arial", 16, "bold"), 
                bg="#38b6ff", fg="white", justify="left").place(x=30, y=140)

        # Caixa de cadastro
        frame = tk.Frame(self.janela, bg="white", padx=25, pady=20)
        frame.place(x=330, y=160)

        tk.Label(frame, text="CADASTRO", font=("Arial", 16, "bold"), bg="white", fg="#2c3e50").pack(pady=(0, 10))

        # Campos
        self.entry_nome = self.criar_entry(frame, "Digite seu nome:")
        self.entry_email = self.criar_entry(frame, "Digite um E-Mail:")
        self.entry_senha = self.criar_entry(frame, "Digite uma senha:")
        self.entry_confirma = self.criar_entry(frame, "Confirme sua senha:")

        # Botão de cadastro
        tk.Button(frame, text="CADASTRAR", bg="#1b4f72", fg="white",
                font=("Arial", 12, "bold"), width=30, command=self.cadastrar_usuario).pack(pady=(15, 5))

        # Imagem do pato
        try:
            pato = PhotoImage(file="pato.png")
            tk.Label(self.janela, image=pato, bg="#38b6ff").place(x=750, y=200)
            self.janela.pato = pato  # Manter referência
        except:
            tk.Label(self.janela, text="[imagem do pato aqui]", bg="#38b6ff", fg="white").place(x=700, y=280)

    def criar_entry(self, master, placeholder, show=None):
        entry = tk.Entry(master, width=35, font=("Arial", 12), fg="gray", show=show)
        entry.insert(0, placeholder)
        entry.bind("<FocusIn>", lambda event: self.limpar_placeholder(event, entry, placeholder))
        entry.pack(pady=8)
        return entry

    def limpar_placeholder(self, event, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black")

    def cadastrar_usuario(self):
        nome = self.entry_nome.get()
        email = self.entry_email.get()
        senha = self.entry_senha.get()
        confirmar = self.entry_confirma.get()

        if not nome or not email or not senha or not confirmar:
            messagebox.showwarning("Campos incompletos", "Por favor, preencha todos os campos.")
            return

        if senha != confirmar:
            messagebox.showerror("Erro", "As senhas não coincidem.")
            return

        try:
            conexao = conectar_banco()
            cursor = conexao.cursor()

            cursor.execute("INSERT INTO usuarios (email, nome, senha) VALUES (?, ?, ?)", (email, nome, senha))
            conexao.commit()
            conexao.close()

            messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")
            self.janela.destroy()
            InterfaceLogin()
            
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Este e-mail já está cadastrado.")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro ao cadastrar: {str(e)}")

# Página Principal
class PaginaPrincipal:
    def __init__(self, email_usuario):
        self.email = email_usuario
        self.janela = tk.Tk()
        self.janela.title("K&M Storage")
        self.janela.geometry("1150x650")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#38b6ff")
        
        self.carregar_nome_usuario()
        self.criar_widgets()
        self.janela.mainloop()

    def carregar_nome_usuario(self):
        conexao = conectar_banco()
        cursor = conexao.cursor()
        cursor.execute("SELECT nome FROM usuarios WHERE email = ?", (self.email,))
        self.nome_usuario = cursor.fetchone()[0]
        conexao.close()

    def criar_widgets(self):
        # Logo no canto superior esquerdo
        try:
            logo_img = PhotoImage(file="logo.png")
            logo_img = logo_img.subsample(1, 1)
            logo_label = tk.Label(self.janela, image=logo_img, bg="#38b6ff")
            logo_label.place(x=10, y=5)
            self.janela.logo_img = logo_img
        except Exception as e:
            print(f"Erro ao carregar logo: {e}")
            tk.Label(self.janela, text="K&M Storage", font=("Arial", 16, "bold"), 
                    bg="#38b6ff", fg="white").place(x=10, y=10)
        
        try:
            icon_img = PhotoImage(file="icon.png")
            self.janela.iconphoto(False, icon_img)
            self.janela.icon_img = icon_img
        except Exception as e:
            print(f"Erro ao carregar ícone: {e}")

        # Mensagem de boas-vindas
        tk.Label(self.janela, text=f"Olá {self.nome_usuario}, escolha uma da opções abaixo:", 
                font=("Arial", 20, "bold"), bg="#38b6ff", fg="white").place(x=350, y=30)

        # Botões principais
        botoes = [
            ("Enviar mercadoria\npara o estoque", "#154360", self.enviar_mercadoria, (350, 100)),
            ("Retirar mercadoria\ndo estoque", "#154360", self.retirar_mercadoria, (600, 100)),
            ("Ver suas mercadorias\nestocadas", "#154360", self.ver_mercadorias, (850, 100)),
            ("Deletar conta", "red", self.deletar_conta, (750, 500)),
            ("Rastrear mercadoria\n(envio via correios)", "green", self.rastrear_mercadoria, (35, 425))
        ]

        for texto, cor, comando, posicao in botoes:
            tk.Button(self.janela, text=texto, font=("Arial", 14, "bold"), bg=cor, fg="white",
                     width=20, height=4, bd=3, relief="solid", command=comando).place(x=posicao[0], y=posicao[1])

        # Aviso lateral
        aviso_frame = tk.Frame(self.janela, bg="orange", bd=3, relief="solid")
        aviso_frame.place(x=30, y=230, width=260, height=160)
        tk.Label(aviso_frame, text="Aviso!", font=("Arial", 16, "bold"), bg="orange", fg="white").pack(anchor="w", padx=10, pady=(10, 0))
        tk.Label(aviso_frame, text="- Por questão de segurança não\n  é permitida a estocagem de\n  produtos alimentares perecíveis \n  ou inflamáveis/explosivos",
                font=("Arial", 12), bg="orange", fg="white", justify="left").pack(anchor="w", padx=10)

        # Imagem do estoque
        try:
            estoque_img = PhotoImage(file="estoque.png")
            estoque_img = estoque_img.subsample(1,1)
            estoque_label = tk.Label(self.janela, image=estoque_img, bg="#38b6ff")
            estoque_label.place(x=310, y=320)
            self.janela.estoque_img = estoque_img
        except Exception as e:
            print(f"Erro ao carregar imagem do estoque: {e}")
            tk.Label(self.janela, text="[Imagem do estoque]", bg="#38b6ff", fg="white").place(x=310, y=320)

        # Informacoes do estoque
        info_text = "Informacões do nosso estoque:\n\n- Localização: PR - Curitiba\nAvenida Industrial Nº145"
        tk.Label(self.janela, text=info_text, font=("Arial", 14, "bold"), bg="#38b6ff", fg="white", justify="left").place(x=740, y=350)

    def enviar_mercadoria(self):
        EnviarMercadoria(self.janela, self.email)

    def retirar_mercadoria(self):
        RetirarMercadoria(self.janela, self.email)

    def ver_mercadorias(self):
        VerMercadorias(self.janela, self.email)
    
    def deletar_conta(self):
        resposta = messagebox.askyesno("Confirmar", "Tem certeza que deseja deletar sua conta?")
        if resposta:
            try:
                conexao = conectar_banco()
                cursor = conexao.cursor()
                cursor.execute("DELETE FROM usuarios WHERE email = ?", (self.email,))
                cursor.execute("DELETE FROM mercadorias WHERE usuario_email = ?", (self.email,))
                cursor.execute("DELETE FROM retiradas WHERE usuario_email = ?", (self.email,))
                conexao.commit()
                conexao.close()
                
                messagebox.showinfo("Sucesso", "Conta deletada com sucesso!")
                self.janela.destroy()
                InterfaceInicio().iniciar()
                
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao deletar conta: {str(e)}")

    def rastrear_mercadoria(self):
        RastrearMercadoria(self.janela, self.email)

# Classes para as funcionalidades da página principal
class EnviarMercadoria:
    def __init__(self, master, email_usuario):
        self.master = master
        self.email = email_usuario
        self.janela = tk.Toplevel(master)
        self.janela.title("Enviar Mercadoria")
        self.janela.geometry("500x400")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#f0f0f0")

        self.criar_widgets()

    def criar_widgets(self):
        tk.Label(self.janela, text="Enviar Mercadoria para Estoque", 
                font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

        # Frame principal
        frame = tk.Frame(self.janela, bg="#f0f0f0")
        frame.pack(pady=20)

        # Nome da mercadoria
        tk.Label(frame, text="Nome da Mercadoria:", bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.entry_nome = tk.Entry(frame, width=30, font=("Arial", 12))
        self.entry_nome.grid(row=0, column=1, padx=10, pady=5)

        # Quantidade
        tk.Label(frame, text="Quantidade:", bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_quantidade = tk.Entry(frame, width=30, font=("Arial", 12))
        self.entry_quantidade.grid(row=1, column=1, padx=10, pady=5)

        # Código de rastreio (opcional)
        tk.Label(frame, text="Código de Rastreio (opcional):", bg="#f0f0f0").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_rastreio = tk.Entry(frame, width=30, font=("Arial", 12))
        self.entry_rastreio.grid(row=2, column=1, padx=10, pady=5)

        # Botão de envio
        tk.Button(self.janela, text="Enviar para Estoque", bg="#4CAF50", fg="white",
                 font=("Arial", 12), command=self.enviar).pack(pady=20)

    def enviar(self):
        nome = self.entry_nome.get()
        quantidade = self.entry_quantidade.get()
        rastreio = self.entry_rastreio.get() or None

        if not nome or not quantidade:
            messagebox.showwarning("Atenção", "Preencha pelo menos nome e quantidade!")
            return

        try:
            quantidade = int(quantidade)
            if quantidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número inteiro positivo!")
            return

        adicionar_mercadoria(self.email, nome, quantidade, rastreio)
        messagebox.showinfo("Sucesso", "Mercadoria enviada para o estoque com sucesso!")
        self.janela.destroy()

class RastrearMercadoria:
    def __init__(self, master, email_usuario):
        self.master = master
        self.email = email_usuario
        self.janela = tk.Toplevel(master)
        self.janela.title("Rastrear Mercadoria")
        self.janela.geometry("600x400")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#f0f0f0")

        self.criar_widgets()

    def criar_widgets(self):
        tk.Label(self.janela, text="Rastrear Mercadoria pelos Correios", 
                font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

        # Frame de entrada
        frame_entrada = tk.Frame(self.janela, bg="#f0f0f0")
        frame_entrada.pack(pady=20)

        tk.Label(frame_entrada, text="Código de Rastreio:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
        self.entry_codigo = tk.Entry(frame_entrada, width=30, font=("Arial", 12))
        self.entry_codigo.grid(row=0, column=1, padx=5)

        tk.Button(frame_entrada, text="Buscar", bg="#2196F3", fg="white",
                 command=self.buscar).grid(row=0, column=2, padx=10)

        # Frame de resultados
        frame_resultados = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultados.pack(pady=10, fill="both", expand=True)

        self.tree = ttk.Treeview(frame_resultados, columns=("Nome", "Quantidade", "Entrada"), show="headings")
        self.tree.heading("Nome", text="Nome da Mercadoria")
        self.tree.heading("Quantidade", text="Quantidade")
        self.tree.heading("Entrada", text="Data de Entrada")
        
        self.tree.column("Nome", width=200)
        self.tree.column("Quantidade", width=100, anchor="center")
        self.tree.column("Entrada", width=150, anchor="center")
        
        self.tree.pack(fill="both", expand=True)

    def buscar(self):
        codigo = self.entry_codigo.get().strip()
        if not codigo:
            messagebox.showwarning("Atenção", "Informe o código de rastreio!")
            return

        # Limpa resultados anteriores
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Busca no banco de dados
        resultados = buscar_por_rastreio(self.email, codigo)
        
        if not resultados:
            messagebox.showinfo("Resultado", "Nenhuma mercadoria encontrada com este código de rastreio.")
            return

        for mercadoria in resultados:
            self.tree.insert("", "end", values=mercadoria)

class RetirarMercadoria:
    def __init__(self, master, email_usuario):
        self.master = master
        self.email = email_usuario
        self.janela = tk.Toplevel(master)
        self.janela.title("Retirar Mercadoria")
        self.janela.geometry("600x500")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#f0f0f0")

        self.criar_widgets()
        self.atualizar_lista()

    def criar_widgets(self):
        tk.Label(self.janela, text="Retirar Mercadoria do Estoque", 
                font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

        # Frame da lista
        frame_lista = tk.Frame(self.janela, bg="#f0f0f0")
        frame_lista.pack(pady=10)

        # Treeview para mostrar as mercadorias
        self.tree = ttk.Treeview(frame_lista, columns=("Nome", "Quantidade", "Entrada"), show="headings")
        self.tree.heading("Nome", text="Nome")
        self.tree.heading("Quantidade", text="Quantidade")
        self.tree.heading("Entrada", text="Data de Entrada")
        self.tree.column("Nome", width=200)
        self.tree.column("Quantidade", width=100, anchor="center")
        self.tree.column("Entrada", width=150, anchor="center")
        self.tree.pack()

        # Frame de controles
        frame_controles = tk.Frame(self.janela, bg="#f0f0f0")
        frame_controles.pack(pady=20)

        tk.Label(frame_controles, text="Quantidade a Retirar:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
        self.entry_quantidade = tk.Entry(frame_controles, width=10, font=("Arial", 12))
        self.entry_quantidade.grid(row=0, column=1, padx=5)

        tk.Button(frame_controles, text="Retirar", bg="#f44336", fg="white",
                 command=self.retirar).grid(row=0, column=2, padx=10)

    def atualizar_lista(self):
        # Limpa a treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Adiciona os itens do banco de dados
        mercadorias = listar_mercadorias(self.email)
        for mercadoria in mercadorias:
            self.tree.insert("", "end", values=(mercadoria[0], mercadoria[1], mercadoria[2]))

    def retirar(self):
        item_selecionado = self.tree.selection()
        if not item_selecionado:
            messagebox.showwarning("Atenção", "Selecione uma mercadoria!")
            return

        quantidade = self.entry_quantidade.get()
        if not quantidade:
            messagebox.showwarning("Atenção", "Informe a quantidade!")
            return

        try:
            quantidade = int(quantidade)
            if quantidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número inteiro positivo!")
            return

        nome_mercadoria = self.tree.item(item_selecionado)['values'][0]
        sucesso, mensagem = retirar_mercadoria(self.email, nome_mercadoria, quantidade)
        
        if sucesso:
            messagebox.showinfo("Sucesso", mensagem)
            self.atualizar_lista()
        else:
            messagebox.showerror("Erro", mensagem)

class VerMercadorias:
    def __init__(self, master, email_usuario):
        self.master = master
        self.email = email_usuario
        self.janela = tk.Toplevel(master)
        self.janela.title("Mercadorias em Estoque")
        self.janela.geometry("800x600")
        self.janela.resizable(True, True)
        self.janela.configure(bg="#f0f0f0")

        self.criar_widgets()
        self.carregar_dados()

    def criar_widgets(self):
        tk.Label(self.janela, text="Suas Mercadorias em Estoque", 
                font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

        # Treeview para mostrar as mercadorias
        self.tree = ttk.Treeview(self.janela, columns=("Nome", "Quantidade", "Entrada", "Rastreio"), show="headings")
        
        # Configuração das colunas
        self.tree.heading("Nome", text="Nome da Mercadoria")
        self.tree.heading("Quantidade", text="Quantidade")
        self.tree.heading("Entrada", text="Data de Entrada")
        self.tree.heading("Rastreio", text="Código de Rastreio")
        
        self.tree.column("Nome", width=200)
        self.tree.column("Quantidade", width=100, anchor="center")
        self.tree.column("Entrada", width=150, anchor="center")
        self.tree.column("Rastreio", width=200, anchor="center")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.janela, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")

    def carregar_dados(self):
        mercadorias = listar_mercadorias(self.email)
        for mercadoria in mercadorias:
            self.tree.insert("", "end", values=mercadoria)

if __name__ == "__main__":
    criar_tabelas()
    InterfaceInicio().iniciar()