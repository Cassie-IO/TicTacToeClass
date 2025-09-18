#tic tac toe
class Gameboard:
    def __init__(self):
        #Gameboard data structure is a simple matrix where positions are encoded as follows:
        #0: empty
        #-1: X
        # 1: O
        #This scheme simplifies the data structure by allowing it to be evaluated with purely arithmetical means

        self.gameboard = [[0,0,0],[0,0,0],[0,0,0]]

    def resetGame(self):
        self.gameboard = [[0,0,0],[0,0,0],[0,0,0]]
        
    #Test to see if a proposed set of move coordinates are in-bounds
    def checkBounds(self, row, column):
        if row >= 0 and row <= 2:
            if column >= 0 and column <= 2:
                return True
        return False

    #Check a board for a win condition
    #If X wins, the vertical, horizontal, or diagonal sum will equal -3
    #If O wins, the vertical, horizontal, or diagonal sum will equal  3
    #No other other gameboard combinations can satisfy this condition, which simplifies evaluation
    def checkBoard(self):
        winnerIs = ""

        horizValue = 0 #used to calculate horizontal values
        vertValue = 0
        diagLeft = 0
        diagRight = 0
        
        #Check horizontal wins:
        for r in range(0,3):
            horizValue = 0
            for c in range(0,3):
                horizValue += self.gameboard[r][c]
            
                if horizValue == 3:
                    winnerIs = "X has won on row " + str(r)
                    return winnerIs
                elif horizValue == -3:
                    winnerIs = "O has won on row " + str(r)
                    return winnerIs

        #Check vertical wins:
        for c in range(0,3):
            vertValue = 0
            for r in range(0,3):
                vertValue += self.gameboard[r][c]

                if vertValue == 3:
                    winnerIs = "X has won on column " + str(c)
                    return winnerIs    
                elif vertValue == -3:
                    winnerIs = "O has won on column " + str(c)
                    return winnerIs

        #Check diagonal wins:
        diagLeft = self.gameboard[0][0] + self.gameboard[1][1] + self.gameboard[2][2]
        diagRight = self.gameboard[0][2] + self.gameboard[1][1] + self.gameboard[2][0]

        if diagLeft == 3: 
            winnerIs = "X has won on the left diagonal"
        if diagLeft == -3:
            winnerIs = "O has won on the left diagonal"
        if diagRight == 3:
            winnerIs = "X has won on the right diagonal"
        if diagRight == -3:
            winnerIs = "O has won on the right diagonal"
        
        
        return winnerIs
           
            

    #Sets a valid move and checks if the game has been won
    def setMove(self, row, column, symbol):
        if self.checkBounds(row,column) == True:
            if self.getData(row,column) == 0:
                self.gameboard[row][column] = symbol
                boardStatus = self.checkBoard()
                if boardStatus != "":
                     print("Winner! " + boardStatus)



                

    #Gets data from a location
    def getData(self, row, column):
        if self.checkBounds(row,column) == True:
            return self.gameboard[row][column]



#Class unit test validation
newgame = Gameboard() # new gameboard 
newgame.setMove(2,2,-1)
newgame.setMove(0,0,-1)
newgame.setMove(1,0,-1) #make a valid move
newgame.setMove(2,0,-1)
newgame.setMove(4,1,1) #Out-of-bounds tests
newgame.setMove(2,5,1)
print(newgame.gameboard)

newgame.resetGame()
print("New Game Started!")
newgame.setMove(0,0,1)
newgame.setMove(0,1,1)
newgame.setMove(0,2,1)
newgame.setMove(1,1,-1)
newgame.setMove(2,0,-1)
print(newgame.gameboard)

newgame.resetGame()
print("New Game Started!")
newgame.setMove(0,0,1)
newgame.setMove(1,1,1)
newgame.setMove(2,2,1)

newgame.resetGame()
print("New Game Started!")
newgame.setMove(0,2,1)
newgame.setMove(1,1,1)
newgame.setMove(2,0,1)




