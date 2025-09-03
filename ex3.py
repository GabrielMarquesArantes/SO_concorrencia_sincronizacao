from threading import Lock, Thread, Semaphore  # Importa as classes necessárias para o controle de concorrência.
import time  # Importa a biblioteca time para adicionar atrasos nas operações.
import random  # Importa random para gerar números aleatórios.

# A classe appBanco representa uma conta de banco de um cliente, com saldo, mutex e semáforo para controle de concorrência.
class appBanco():
    def __init__(self):  
        self.saldo = random.randint(-500, 1000)  # Inicializa o saldo com um valor aleatório entre -500 e 1000.
        self.mutex = Lock()  # Cria um mutex para impedir acesso simultâneo ao saldo.
        self.semaforo = Semaphore(5)  # Cria um semáforo para permitir até 5 acessos simultâneos ao saldo.

    def __str__(self):
        return f"Saldo: {self.saldo}"  # Representa a instância da classe como uma string mostrando o saldo atual.

    def credito(self, valor):  
        self.mutex.acquire()  # Adquire o lock (mutex) para garantir exclusividade no acesso ao saldo.
        time.sleep(random.randint(0,1))  # Adiciona um atraso aleatório de 0 ou 1 segundo.
        self.saldo += valor  # Adiciona o valor fornecido ao saldo.
        self.mutex.release()  # Libera o lock após a operação de crédito.

    def debito(self, valor):  
        self.mutex.acquire()  # Adquire o lock para garantir que apenas um thread acesse o saldo de cada vez.
        time.sleep(random.randint(0,1))  # Adiciona um atraso aleatório de 0 ou 1 segundo.
        self.saldo -= valor  # Subtrai o valor fornecido do saldo.
        self.mutex.release()  # Libera o lock após a operação de débito.

    def saldo_atual(self):  
        self.semaforo.acquire()  # Adquire o semáforo para controlar o número de acessos simultâneos (até 5).
        self.mutex.acquire()  # Adquire o lock para garantir exclusividade no acesso ao saldo durante a leitura.
        self.mutex.release()  # Libera o lock logo após, já que não é necessário modificar o saldo.
        time.sleep(random.randint(0,1))  # Adiciona um atraso aleatório de 0 ou 1 segundo.
        saldo_atual = self.saldo  # Lê o saldo atual do cliente.
        self.semaforo.release()  # Libera o semáforo após a leitura.
        return saldo_atual  # Retorna o saldo atual.


# Função principal que cria os clientes e realiza operações concorrentes usando threads.
def main(max_cliente):  
    cliente = []  # Lista para armazenar os clientes (instâncias de appBanco).
    t = []  # Lista para armazenar as threads.
    
    # Cria max_cliente instâncias da classe appBanco, representando os clientes do banco.
    for i in range(max_cliente):
        cliente.append(appBanco())
    
    # Cria 20 threads que fazem operações de crédito, débito ou consulta de saldo em clientes aleatórios. *
    for i in range(20):
        rand_cliente = random.randint(0, max_cliente-1)  # Seleciona um cliente aleatório.
        rand_oper = random.randint(0, 2)  # Seleciona uma operação aleatória: 0 (crédito), 1 (débito), 2 (consulta de saldo).
        
        if rand_oper == 0:  # Se a operação for crédito...
            args = random.randint(10,1000)  # Gera um valor aleatório para o crédito.
            t.append(Thread(target=cliente[rand_cliente].credito, args=(args,)))  # Cria uma thread para a operação de crédito.
            t[i].start()  # Inicia a thread.
            print(f"cliente {rand_cliente+1} fez um credito de {args}")  # Exibe a operação realizada.
        
        elif rand_oper == 1:  # Se a operação for débito...
            args = random.randint(10,1000)  # Gera um valor aleatório para o débito.
            t.append(Thread(target=cliente[rand_cliente].debito, args=(args,)))  # Cria uma thread para a operação de débito.
            t[i].start()  # Inicia a thread.
            print(f"cliente {rand_cliente+1} fez um debito de {args}")  # Exibe a operação realizada.
        
        else:  # Se a operação for consulta de saldo...
            t.append(Thread(target=cliente[rand_cliente].saldo_atual))  # Cria uma thread para a operação de consulta de saldo.
            t[i].start()  # Inicia a thread.
            print(f"cliente {rand_cliente+1} consultou o saldo de {cliente[rand_cliente].saldo_atual()}")  # Exibe o saldo atual.
    
    # Espera todas as threads terminarem antes de finalizar.
    for thread in t:
        thread.join()  # Aguarda o término de cada thread.
    
    print("All threads have finished")  # Exibe a mensagem quando todas as threads terminarem.

# Função principal chamada com 5 clientes. *
#while True:
main(5)