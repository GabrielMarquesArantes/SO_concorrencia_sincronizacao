from threading import Semaphore, Thread, Lock
import time
import random 


import tkinter as tk

# Classe para a representação visual da solução
class ClientesApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Status dos Clientes")
        self.geometry("600x400")
        
        # Variáveis de exemplo
        self.clientes_perdidos = 0
        self.clientes_esperando = 0
        self.cortando_cabelo = False
        
        # Widgets
        self.create_widgets()
        
        # Atualiza a interface
        self.update_interface()
    
    def create_widgets(self):
        # Título com clientes perdidos
        self.title_label = tk.Label(self, text=f"Clientes perdidos: {self.clientes_perdidos}", font=("Helvetica", 16))
        self.title_label.pack(pady=10)
        
        # Canvas para desenhar os círculos
        self.canvas = tk.Canvas(self, bg='white', height=200)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Status do cliente
        self.status_label = tk.Label(self, text="", font=("Helvetica", 14))
        self.status_label.pack(pady=10)
    
    def update_interface(self):
        # Atualiza o título
        self.title_label.config(text=f"Clientes perdidos: {self.clientes_perdidos}")
        
        # Desenha os círculos no canvas
        self.canvas.delete("all")
        circle_radius = 20
        padding = 10
        total_width = self.canvas.winfo_width()
        start_x = (total_width - (self.clientes_esperando * (circle_radius * 2 + padding) - padding)) // 2
        
        for i in range(self.clientes_esperando):
            x = start_x + i * (circle_radius * 2 + padding)
            y = self.canvas.winfo_height() // 2
            self.canvas.create_oval(x, y - circle_radius, x + circle_radius * 2, y + circle_radius, fill='blue', outline='black')
        
        # Atualiza o status do cliente
        status_text = "Cortando Cabelo" if self.cortando_cabelo else "Dormindo"
        self.status_label.config(text=status_text)
    
    def set_clientes_perdidos(self, count):
        self.clientes_perdidos = count
        self.update_interface()
    
    def set_clientes_esperando(self, count):
        self.clientes_esperando = count
        self.update_interface()
    
    def set_cortando_cabelo(self, status):
        self.cortando_cabelo = status
        self.update_interface()
 
    
    
    
app = ClientesApp()
indice_de_pessoas_em_espera = 0
atualizar_espera = Lock()
# O número de pessoas na fila é respeitado entre as threads através do 
# mutex

def adicionar_cliente():
    global indice_de_pessoas_em_espera

    atualizar_espera.acquire()
    if indice_de_pessoas_em_espera < 5:
        indice_de_pessoas_em_espera+=1
        print("Adicionando na fila")
        app.set_clientes_esperando(indice_de_pessoas_em_espera)
    else:
        print("Fila cheia")
        app.set_clientes_perdidos(app.clientes_perdidos + 1)
    atualizar_espera.release()



def cortar_cabelos():
    global indice_de_pessoas_em_espera
    
    while True:

        while indice_de_pessoas_em_espera == 0:
            print("dormir")
            app.set_cortando_cabelo(False)
            time.sleep(10)
        
        # Cortar cabelo
        
        print("cortar cabelo")
        app.set_cortando_cabelo(True)
        atualizar_espera.acquire()
        indice_de_pessoas_em_espera -= 1
        app.set_clientes_esperando(indice_de_pessoas_em_espera)
        atualizar_espera.release()
        time.sleep(1)


def adicionar_clientes_continuamente():

    while True:
        time.sleep(1 + random.random()*2)
        adicionar_cliente()


Thread(target=cortar_cabelos).start()
Thread(target=adicionar_clientes_continuamente).start()

app.mainloop()