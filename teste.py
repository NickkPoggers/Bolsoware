import tkinter as tk 


def teste():

    # Cria a janela com a imagem do bolsonabo
    window = tk.Tk()
    window.title("Meu pipi no seu popo")
    image = tk.PhotoImage(file="bolsonaro_oclin.png")
    label = tk.Label(window, image=image).pack()

    # Variaveis do local onde a janela vai ficar
    x = 0
    y = window.winfo_screenheight() // 2

    # Função que executa o movimento
    def mover():
        # Declara a manipulação da variavel "x" fora de escopo (nonlocal)
        nonlocal x
        x += 80
        # Define o tamanho e posição da janela
        window.geometry(f"554x554+{x}+{y}")
        # Executa a função "mover()" a cada 20 milisegundos
        window.after(20, mover)

        # A janela faz KABOOM quando chega no final da tela
        largura = window.winfo_screenwidth()
        if x > largura:
            window.destroy()
            print("cabo")

    mover()    
    window.mainloop()

teste()
