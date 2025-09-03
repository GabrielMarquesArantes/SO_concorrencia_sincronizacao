from threading import Semaphore, Thread, Lock
import time
import random
import tkinter as tk
import math

# 1)

'''
 Em uma mesa circular N filósofos estão sentados. Em frente a cada filósofo há um prato e ao lado de cada prato há somente um hashi para que os filósofos possam 
 comer macarrão. Para comer, um filósofo precisa pegar dois hashis, que estão localizados a sua esquerda e a sua direita, respectivamente. 
 Note que um filósofo compartilha os hashis com os filósofos sentados ao seu lado. Sua tarefa é desenvolver um algoritmo que coordene o processo de comer e 
 pensar de um filósofo. Caso um filósofo não consiga pegar os dois hashis, ele deverá deixar os hashis novamente na mesa para evitar a ocorrência de impasses 
 e inanição e pensar. Após terminar de pensar, ele deverá tentar comer novamente
'''

print("começando")


# Classe criada para lidar com a parte visual da representação da solução
class FilosofosApp(tk.Tk):
    def __init__(self, num_filosofos):
        super().__init__()
        self.num_filosofos = num_filosofos
        self.title("Problema dos Filósofos")
        self.geometry("600x600")
        self.canvas = tk.Canvas(self, bg='white')
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.filosofo_comendo = [tk.BooleanVar(value=False) for _ in range(num_filosofos)]  # False -> não está em uso, True -> está em uso

        self.update_filosofos()

    def draw_filosofos(self):
        self.canvas.delete("all")
        angle = 360 / self.num_filosofos
        radius = 250
        center_x = self.winfo_width() // 2
        center_y = self.winfo_height() // 2

        for i in range(self.num_filosofos):
            theta = angle * i
            rad = theta * (3.14159265 / 180)
            x = center_x + radius * math.sin(rad) + 10 * i
            y = center_y - radius * math.cos(rad) + 10*i
            color = 'blue' if not self.filosofo_comendo[i].get() else 'red'
            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill=color, outline='black')

    def update_filosofos(self):
        self.draw_filosofos()
        self.after(100, self.update_filosofos)


nome_filosofos = ['A', 'B', 'C', 'D', 'E']

numero_de_filosofos = len(nome_filosofos)

# Cada hashi tem um mutex, para que exista a condição de tentar 
# pegar o hashi, ou falhar
hashis = [Lock() for hashi in nome_filosofos] 
print("iniciando app")
filosofo_view = FilosofosApp(numero_de_filosofos)


def comportamento_filosofo(id_filosofo):

  while True:
        # Filosofando (pensando)
        print(f"Filosofo {nome_filosofos[id_filosofo]} pensando ")
        filosofo_view.filosofo_comendo[id_filosofo].set(False)
        time.sleep(4)
        primeiro_hashi = id_filosofo
        segundo_hashi = (id_filosofo + 1) % numero_de_filosofos
# Adquire o primeiro hashi
        hashis[primeiro_hashi].acquire()

        # Tenta adquirir o segundo hashi, não bloqueando a thread 
        # para que seja possível soltar o primeiro hashi se o segundo 
        # está ocupado
        if hashis[segundo_hashi].acquire(blocking=False):
            # Se conseguiu adquirir ambos os hashis, come        
            filosofo_view.filosofo_comendo[id_filosofo].set(True)
            print(f"Filosofo {nome_filosofos[id_filosofo]} comendo ")
            time.sleep(2 + random.random())  # Corrigido para gerar número aleatório
            # Libere ambos os hashis
            hashis[segundo_hashi].release()
            hashis[primeiro_hashi].release()
        else:
            # Se não conseguiu adquirir o segundo hashi, libera o primeiro e pensa
            hashis[primeiro_hashi].release()


print("criando threads")

threads = []
for filosofo in range(numero_de_filosofos):
  threads.append(Thread(target=comportamento_filosofo, args=(filosofo,)))

for t in threads:
    t.start()

# Wait for all threads to finish.
#for t in threads:
#    t.join()
print("main loop")
filosofo_view.mainloop()
print("fim")