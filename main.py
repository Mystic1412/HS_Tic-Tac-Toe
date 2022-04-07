import random
board = ('1 | 2 | 3\n----------\n4 | 5 | 6\n----------\n7 | 8 | 9')
print(board)

print("\n--------------------------------------------\n")
UsedNum = []
UserPickedNum = []
def UserMove():
  global board
  global UsedNum
  global UserPickedNum
  userX = int(input("Pick a number for your position: "))
  while (userX in UsedNum) == True:
    print("\ntry again")
    userX = int(input("Pick a number for your position: "))
  while userX > 9:
    print("\ntry again")
    userX = int(input("Pick a number between 1-9: "))
  if (userX in UsedNum) == False:
    UsedNum.append(userX)
    UserPickedNum.append(userX)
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
    
  print()
  print(board)
  print("\n--------------------------------------------\n")
  print(UsedNum)

def CompMove():
  global board
  global UsedNum
  CompO = random.randint(1,9)
  while(CompO in UsedNum) == True:
    CompO = random.randint(1,9)
  if (CompO in UsedNum) == False:
    print("Computer picked:", CompO)
    UsedNum.append(CompO)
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

#--------------------------
Comp_or_Human = random.randint(0,1) #For who starts the game computer or 
if Comp_or_Human == 0:
  print("You First\n")
elif Comp_or_Human == 1:
  print('Computer First\n')
#--------------------------
Winning = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[3,6,9]]

while len(UsedNum) != 9:
  if Comp_or_Human == 0:
    UserMove()
    Comp_or_Human += 1
  elif Comp_or_Human == 1:
    CompMove()
    Comp_or_Human -= 1

if len(UsedNum) == 9:
  print("You Tied")
  print("Better Luck Next Time")
    
