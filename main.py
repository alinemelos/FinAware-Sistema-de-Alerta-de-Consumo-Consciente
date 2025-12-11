import time
import pygetwindow as gw
import tkinter as tk
from tkinter import ttk

# Palavras que disparam o alerta
palavras_chave = ["ifood", "shopee", "amazon", "steam", "mercado livre", "aliexpress"]

# Função para exibir o alerta estilizado
def exibir_alerta(site):
    janela = tk.Tk()
    janela.title("FinAware - Consumo Consciente")
    janela.geometry("400x230")
    janela.configure(bg="#f9fafb")
    janela.resizable(False, False)
    
    # Centraliza na tela
    janela.eval('tk::PlaceWindow . center')

    # Cabeçalho
    titulo = tk.Label(
        janela,
        text="⚠️ Alerta de Consumo Impulsivo!",
        font=("Segoe UI", 14, "bold"),
        bg="#f9fafb",
        fg="#e63946"
    )
    titulo.pack(pady=(15, 5))

    # Texto principal
    texto = tk.Label(
        janela,
        text=(
            f"Você está acessando o site {site.capitalize()}.\n\n"
            "Reflita antes de prosseguir:\n"
            "Este gasto é realmente necessário?\n"
            "Está dentro do seu orçamento mensal?"
        ),
        font=("Segoe UI", 11),
        bg="#f9fafb",
        fg="#333",
        justify="center",
        wraplength=360
    )
    texto.pack(pady=(5, 10))

    # Frame dos botões
    frame_botoes = tk.Frame(janela, bg="#f9fafb")
    frame_botoes.pack(pady=10)

    estilo = ttk.Style()
    estilo.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)

    def confirmar():
        janela.destroy()

    def cancelar():
        janela.destroy()

    btn_confirmar = ttk.Button(frame_botoes, text="Sim, prosseguir ", command=confirmar)
    btn_confirmar.grid(row=0, column=0, padx=10)

    btn_cancelar = ttk.Button(frame_botoes, text="Cancelar ", command=cancelar)
    btn_cancelar.grid(row=0, column=1, padx=10)

    janela.mainloop()


print(">> FinAware monitorando janelas abertas... (Ctrl+C para encerrar)\n")

try:
    while True:
        janelas = gw.getWindowsWithTitle('')
        for j in janelas:
            titulo = j.title.lower()
            for palavra in palavras_chave:
                if palavra in titulo:
                    exibir_alerta(palavra)
                    time.sleep(10)  # pausa para evitar alertas repetidos
        time.sleep(2)
except KeyboardInterrupt:
    print("\n>>Monitoramento encerrado.")
