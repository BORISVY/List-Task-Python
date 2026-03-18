import json
import os
from datetime import datetime
from task import Task

class TaskManager():
    def __init__(self):
        self.document = "tasklist.json"
        self.task_list = self.load_task()

    def load_task(self):
        if os.path.exists(self.document):
            try: 
                with open(self.document, "r", encoding="utf-8") as arq:
                    return json.load(arq)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def return_menu(self):
        input("\nPressione ENTER para voltar ao menu...")
    
    def save(self):
        with open(self.document, "w", encoding="utf-8") as arq:
            json.dump(self.task_list, arq, indent=4, ensure_ascii=False)   

    def reorder_ids(self):
        for index, task in enumerate(self.task_list, start=1):
            task["ID"] = str(index).zfill(5)

    def new_task(self, title, desc, created_at = datetime.now().strftime("%d/%m/%Y %H:%M"), status = "Pendente"):
        """Cria um objeto Task, converte em dict e salva na lista"""
        new_t = Task(None, title, desc, created_at, status)  
        self.task_list.append(new_t.to_dict())
        self.reorder_ids()
        self.save()
        print(f"Tarefa '{title}' salva com sucesso!")

    def remove_task(self, id_for_remove):
        try:
            # Verifica se a lista não está vazia antes de começar
            if not self.task_list:
                print("A lista de tarefas está vazia!")
                return
            # Filtra a lista
            nova_lista = [t for t in self.task_list if int(t["ID"]) != int(id_for_remove)]
            if len(nova_lista) == len(self.task_list):
                print(f"ID {id_for_remove} não encontrado!")
                return
            self.task_list = nova_lista
            self.reorder_ids() 
            self.save() # Se o arquivo estiver aberto/travado, o 'except' captura
            print(f"Tarefa {id_for_remove} removida e IDs reorganizados!")
            self.return_menu()
        except ValueError:
            print("Erro: O ID enviado para a remoção é inválido (deve ser um número).")
        except Exception as e:
            print(f"Ocorreu um erro ao remover: {e}")

    def list_task(self):
        os.system("clear")
        """ Função que exibe uma listagem das tarefas cadastrados no arquivo .json"""
        if not self.task_list:
            print("Nenhuma tarefa cadastrada!")
            return
        print(f"{'ID':<5} | {'TÍTULO':<30} | {'DESCRIÇÂO': <100} | {'CREATED AT':<20} | {'STATUS':<12}") # Cabeçalho alinhado
        print("-" * 45)
        for task in self.task_list:
            iid = task.get("ID")
            title = task.get("Title")
            desc = task.get("Desc")
            created_at = task.get("Created at")
            status = task.get("Status")
            print(f"{iid:<5} | {title:<30} | {desc:<100} | {created_at:<20} | {status:<12}")

    def conclude_task(self):
        os.system("clear")
        """ Função que exibe uma listagem das tarefas cadastrados no arquivo json e
        pede ao usuário para digitar o código da tarefa que quer concluir"""
        self.list_task()
        try: 
            id_task = int(input("Digite o ID da tarefa para concluir (ex: 00001):"))
        except ValueError:
            print("Digite apenas números!")
            self.return_menu()
            return
        for task in self.task_list:
            if int(task["ID"]) == int(id_task):
                task["Status"] = "Concluida"
                break
        self.save()
        print(f"Tarefa {id_task} concluída com sucesso!")
        input("\nPressione ENTER para confirmar")
        os.system("clear")
        self.list_task()
        self.return_menu()

    def locate_task(self):
        try:
            os.system("clear")
            title_task = input("Digite o título para localizar(ex: Ir ao Mercado):").strip().lower()

            if not title_task:
                print("O título não pode está vazio!")
                return
            found = False
            print(f"{'ID':<5} | {'TÍTULO':<30} | {'DESCRIÇÂO': <100} | {'CREATED AT':<20} | {'STATUS':<12}") # Cabeçalho alinhado
            print("-" * 45)
            for task in self.task_list:
                if title_task in task["Title"].lower():
                    iid = task.get("ID")
                    title = task.get("Title")
                    desc = task.get("Desc")
                    created_at = task.get("Created at")
                    status = task.get("Status")
                    print(f"{iid:<5} | {title:<30} | {desc:<100} | {created_at:<20} | {status:<12}")
                    found = True
            if not found:
                print("\nNenhuma tarefa encontrada com este título.")
        except KeyboardInterrupt:
            print("\nBusca cancelada pelo usuário.")
        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")
        finally:
            self.return_menu()

    def task_in_order(self):
        os.system("clear")
        """ Função que exibe uma listagem das tarefas cadastrados no arquivo .json"""
        if not self.task_list:
            print("Nenhuma tarefa cadastrada!")
            return
        print(f"{'ID':<5} | {'TÍTULO':<30} | {'DESCRIÇÂO': <100} | {'CREATED AT':<20} | {'STATUS':<12}") # Cabeçalho alinhado
        print("-" * 45)
        self.task_list.sort(key=lambda task: task["Status"])
        for task in self.task_list:
            iid = task.get("ID")
            title = task.get("Title")
            desc = task.get("Desc")
            created_at = task.get("Created at")
            status = task.get("Status")
            print(f"{iid:<5} | {title:<30} | {desc:<100} | {created_at:<20} | {status:<12}")
        self.return_menu()