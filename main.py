import random
board = ('1 | 2 | 3\n----------\n4 | 5 | 6\n----------\n7 | 8 | 9')
print(board)

print("\n--------------------------------------------\n")
UsedNum = []
def UserMove():
  global board
  global UsedNum
  userX = int(input("Pick a number for your position: "))
     
  if userX == 1:
    board = board.replace("1", "X")
  elif userX == 2:
    board = board.replace("2", "X")
  elif userX == 3:
    board = board.replace("3", "X")
  elif userX == 4:
    board = board.replace("4", "X")
  elif userX == 5:
    board = board.replace("5", "X")
  elif userX == 6:
    board = board.replace("6", "X")
  elif userX == 7:
    board = board.replace("7", "X")
  elif userX == 8:
    board = board.replace("8", "X")
  elif userX == 9:
    board = board.replace("9", "X")
  UsedNum.append(userX)
  print()
  print(board)
  print("\n--------------------------------------------\n")

def CompMove():
  global board
  CompO = random.randint(1,9)
  if CompO == 1:
    board = board.replace("1", "O")
  elif CompO == 2:
    board = board.replace("2", "O")
  elif CompO == 3:
    board = board.replace("3", "O")
  elif CompO == 4:
    board = board.replace("4", "O")
  elif CompO == 5:
    board = board.replace("5", "O")
  elif CompO == 6:
    board = board.replace("6", "O")
  elif CompO == 7:
    board = board.replace("7", "O")
  elif CompO == 8:
    board = board.replace("8", "O")
  elif CompO == 9:
    board = board.replace("9", "O")
  print()
  print(CompO)
  print(board)
  print("\n--------------------------------------------\n")


Comp_or_Human = random.randint(0,1) #For who starts the game computer or 
if Comp_or_Human == 0:
  print(Comp_or_Human)
  print("You First\n")
elif Comp_or_Human == 1:
  print(Comp_or_Human)
  print('Computer First\n')


while True:
  if Comp_or_Human == 0:
    UserMove()
    Comp_or_Human += 1
  elif Comp_or_Human == 1:
    CompMove()
    Comp_or_Human -= 1
