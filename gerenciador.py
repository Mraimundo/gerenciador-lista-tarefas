def adicionar_tarefa(tarefas, nome_tarefa):
  tarefa = {"tarefa": nome_tarefa, "completa": False}
  tarefas.append(tarefa)
  print("Tarefa adicionada com sucesso!")
  return
# "✗"
def ver_tarefas(tarefas):
  if not tarefas:
    print("Nenhuma tarefa encontrada.")
    return

  print("\nLista de Tarefas:")
  for indice, tarefa in enumerate(tarefas, start=1):
    status = "✓" if tarefa["completa"] else ""
    nome_tarefa = tarefa["tarefa"]
    print(f"{indice}. [{status}] {nome_tarefa}")
  return

def atualizar_tarefa(tarefas, indice_tarefa, nova_tarefa):
  
  indice_tarefa_ajustado = int(indice_tarefa) - 1

  if indice_tarefa_ajustado >= 0 and indice_tarefa_ajustado < len(tarefas):
    tarefas[indice_tarefa_ajustado]["tarefa"] = nova_tarefa
    print(f"Tarefa {indice_tarefa_ajustado + 1} atualizada para {nova_tarefa} com sucesso!")
  else:
    print("Índice inválido.")
  return

def completar_tarefa(tarefas, indice_tarefa):
  indice_tarefa_ajustado = int(indice_tarefa) - 1

  if indice_tarefa_ajustado >= 0 and indice_tarefa_ajustado < len(tarefas):
    tarefas[indice_tarefa_ajustado]["completa"] = True
    print(f"Tarefa {indice_tarefa_ajustado + 1} marcada como completa!")
  else:
    print("Índice inválido.")
  return

  # tarefas[:] = [tarefa for tarefa in tarefas if not tarefa["completa"]]
def deletar_tarefas_completadas(tarefas):
  for tarefa in tarefas:
    if tarefa["completa"]:
      tarefas.remove(tarefa)
  print("Tarefas completadas foram deletadas com sucesso!")
  return


tarefas = []
while True:
  print("\nMenu do Gerenciador de Lista de Tarefas:")
  print("1. Adicionar Tarefa")
  print("2. Ver Tarefas")
  print("3. Atualizar Tarefa")
  print("4. Completar Tarefa")
  print("5. Deletar tarefas completadas")
  print("6. Sair")

  escolha = input("Digite a sua escolha: ")

  if escolha == "1":
    nome_tarefa = input("Digite o nome da tarefa: ")
    adicionar_tarefa(tarefas, nome_tarefa)

  elif escolha == "2":
    ver_tarefas(tarefas)  

  elif escolha == "3":
    ver_tarefas(tarefas)
    indice_tarefa = input("Digite o número da tarefa que deseja atualizar: ")
    nova_tarefa = input("Digite o novo nome da tarefa: ")
    atualizar_tarefa(tarefas, indice_tarefa, nova_tarefa)

  elif escolha == "4":
    ver_tarefas(tarefas)
    indice_tarefa = input("Digite o número da tarefa que deseja marcar como completa: ")
    completar_tarefa(tarefas, indice_tarefa)

  elif escolha == "5":
    deletar_tarefas_completadas(tarefas)
    ver_tarefas(tarefas)

  elif escolha == "6":
    break

print("Programa finalizado.")