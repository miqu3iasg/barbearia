import customtkinter as ctk

def criar():
    resultado.insert("end", "Cliente criado\n")

def listar():
    resultado.insert("end", "Lista de clientes\n")

def atualizar():
    resultado.insert("end", "Cliente atualizado\n")

def remover():
    resultado.insert("end", "Cliente removido\n")

# janela
janela = ctk.CTk()
janela.title("Barbearia")
janela.geometry("500x700")

# IP e porta
texto_ip = ctk.CTkLabel(janela, text="IP")
texto_ip.pack()
campo_ip = ctk.CTkEntry(janela)
campo_ip.pack()
texto_porta = ctk.CTkLabel(janela, text="Porta")
texto_porta.pack()
campo_porta = ctk.CTkEntry(janela)
campo_porta.pack()

# abas
abas = ctk.CTkTabview(janela)
abas.pack()
aba_criar = abas.add("Criar")
aba_listar = abas.add("Listar")
aba_atualizar = abas.add("Atualizar")
aba_remover = abas.add("Remover")

# tela criar
texto_nome = ctk.CTkLabel(aba_criar, text="Nome")
texto_nome.pack()
campo_nome = ctk.CTkEntry(aba_criar)
campo_nome.pack()
texto_telefone = ctk.CTkLabel(aba_criar, text="Telefone")
texto_telefone.pack()
campo_telefone = ctk.CTkEntry(aba_criar)
campo_telefone.pack()
botao_criar = ctk.CTkButton(aba_criar, text="Criar", command=criar)
botao_criar.pack()

# tela listar
botao_listar = ctk.CTkButton(aba_listar, text="Listar", command=listar)
botao_listar.pack()

# tela atualizar
texto_id_atualizar = ctk.CTkLabel(aba_atualizar, text="ID")
texto_id_atualizar.pack()
campo_id_atualizar = ctk.CTkEntry(aba_atualizar)
campo_id_atualizar.pack()
texto_novo_nome = ctk.CTkLabel(aba_atualizar, text="Novo nome")
texto_novo_nome.pack()
campo_novo_nome = ctk.CTkEntry(aba_atualizar)
campo_novo_nome.pack()
texto_novo_telefone = ctk.CTkLabel(aba_atualizar, text="Novo telefone")
texto_novo_telefone.pack()
campo_novo_telefone = ctk.CTkEntry(aba_atualizar)
campo_novo_telefone.pack()
botao_atualizar = ctk.CTkButton(aba_atualizar, text="Atualizar", command=atualizar)
botao_atualizar.pack()

# tela remover
texto_id_remover = ctk.CTkLabel(aba_remover, text="ID")
texto_id_remover.pack()
campo_id_remover = ctk.CTkEntry(aba_remover)
campo_id_remover.pack()
botao_remover = ctk.CTkButton(aba_remover, text="Remover", command=remover)
botao_remover.pack()

# area de exibicao
resultado = ctk.CTkTextbox(janela, width=400, height=100)
resultado.pack()

janela.mainloop()