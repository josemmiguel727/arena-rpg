import random

nome = input('Digite o nome do seu Herói: ')

heroi = {'nome': nome,
         'hp': 100,
         'dano': 20}

goblin = {'nome': 'Goblin',
         'hp': 80,
         'dano': 15}

def ataques():

  dano_heroi = random.randint(1, heroi["dano"])
  goblin["hp"] -= dano_heroi
  print(f'Você deu um dano de {dano_heroi} hp!')
  if goblin["hp"] <= 0:
    print('VOCÊ DERROTOU O GOBLIN!!')

  else:
    dano_goblin = random.randint(1, goblin["dano"])
    heroi["hp"] -= dano_goblin
    print(f'Goblin te deu um dano de {dano_goblin} hp!')

  if heroi["hp"] <= 0:
    print('Não... herói... Você está morto..')

def hp_restante():
  print(f'''{heroi["nome"]}: {heroi["hp"]}hp
  GOBLIN: {goblin["hp"]}hp''')

while heroi["hp"] > 0 and goblin["hp"] > 0:
  hp_restante()

  print('''O QUE VOCÊ DESEJA, HERÓI?

  ------------
  1 - Atacar |
  -----------|
  2 - Fugir  |
  ------------
  ''')
  opcao_batalha = int(input('O que desejas? (1/2): '))
  if opcao_batalha == 1:
    ataques()
  elif opcao_batalha == 2:
    print('Fugiu com sucesso!')
    break
  else:
    print('Opção errada, Herói. Tem certeza que consegue batalhar?')
