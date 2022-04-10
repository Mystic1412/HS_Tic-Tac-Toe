Game = True #to keep the game going

#--------Score Board--------

HumanWins = 0
ComputerWins = 0
Ties = 0

#--------Score Board--------

while Game == True:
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
    userX = abs(int(input("Pick a number for your position: ")))
    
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
  
  CompPickedNum = []
  
  def CompMove():
    global board
    global UsedNum
    global CompPickedNum
    CompO = random.randint(1,9)
    
    while (CompO in UsedNum) == True:
      CompO = random.randint(1,9)
      
    if (CompO in UsedNum) == False:
      print("Computer picked:", CompO)
      UsedNum.append(CompO)
      CompPickedNum.append(CompO)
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
    print(board)
    print("\n--------------------------------------------\n")
  
  #--------------------------
  Comp_or_Human = random.randint(0,1) #For who starts the game computer or 
  if Comp_or_Human == 0:
    print("You First\n")
  elif Comp_or_Human == 1:
    print('Computer First\n')
  #--------------------------
  
  row1 = [1,2,3]
  row2 = [4,5,6]
  row3 = [7,8,9]
  column1 = [1,4,7]
  column2 = [2,5,8]
  column3 = [3,6,9]
  d1 = [1,5,9]
  d2 = [3,5,7]
  
  
  KeepGoing = True
  
  def Win():
    global KeepGoing
    global HumanWins
    
    print("YOU WIN!\n")
    KeepGoing = False
    HumanWins += 1
    print("You  -   Tie   -  Computer")
    print("",HumanWins,'  -   ',Ties, '   -     ',ComputerWins)
    
  def CompWin():
    global KeepGoing
    global ComputerWins
    
    print("COMPUTER WIN!\n")
    KeepGoing = False
    ComputerWins += 1
    print("You  -   Tie   -  Computer")
    print("",HumanWins,'  -   ',Ties, '   -     ',ComputerWins)
    
  while len(UsedNum) != 9 and KeepGoing == True:   
    if Comp_or_Human == 0:
      UserMove()
      Comp_or_Human += 1
    elif Comp_or_Human == 1:
      CompMove()
      Comp_or_Human -= 1
      
    R1win = 0
    R2win = 0
    R3win = 0
    C1win = 0
    C2win = 0
    C3win = 0
    D1win = 0
    D2win = 0
    
    for value in UserPickedNum:
      if value in row1:
        R1win += 1
        if R1win == 3:
          Win()
          
      if value in row2:
        R2win += 1
        if R2win == 3:
          Win()
          
      if value in row3:
        R3win += 1
        if R3win == 3:
          Win()
          
      if value in column1:
        C1win += 1
        if C1win == 3:
          Win()
          
      if value in column2:
        C2win += 1
        if C2win == 3:
          Win()
          
      if value in column3:
        C3win += 1
        if C3win == 3:
          Win()
          
      if value in d1:
        D1win += 1
        if D1win == 3:
          Win()
          
      if value in d2:
        D2win += 1
        if D2win == 3:
          Win()
          
    R1win = 0
    R2win = 0
    R3win = 0
    C1win = 0
    C2win = 0
    C3win = 0
    D1win = 0
    D2win = 0
    
    for value in CompPickedNum:
      if value in row1:
        R1win += 1
        if R1win == 3:
          CompWin()
          
      if value in row2:
        R2win += 1
        if R2win == 3:
          CompWin()
          
      if value in row3:
        R3win += 1
        if R3win == 3:
          CompWin()
          
      if value in column1:
        C1win += 1
        if C1win == 3:
          CompWin()
          
      if value in column2:
        C2win += 1
        if C2win == 3:
          CompWin()
          
      if value in column3:
        C3win += 1
        if C3win == 3:
          CompWin()
          
      if value in d1:
        D1win += 1
        if D1win == 3:
          CompWin()
  
      if value in d2:
        D2win += 1
        if D2win == 3:
          CompWin()
    
          
    if len(UsedNum) == 9 and KeepGoing == True:
      print("You Tied")
      print("Better Luck Next Time\n")
      Ties += 1
      print("You  -   Tie   -  Computer")
      print("",HumanWins,'  -   ',Ties, '   -     ',ComputerWins)  


  continuegame = input("\nWould you like to keep playing?\n(1) Yes\n(2) No\n")
  if continuegame == '2':
    Game =False
    print("Thank you for playing :3")
  else:
    print("\n--------------------------------------------\nNEW GAME\n")