class board:
    validChar = ['x','o']

    def __init__(self, player1, player2, currentState=[]):
        self.currentState = [['.'] * 3 for i in range (3)]
        self.player1= player1
        self.player2= player2
    

    def set_board(self, playerTurn):
        print(playerTurn.name, "Turn enter position X and Y: ")
        while True:
            x,y = input().split()
            x = int(x)
            y = int(y)
            if board.validify(x) and board.validify(y):
                if ('.' == self.currentState[x-1][y-1]):
                    self.currentState[x-1][y-1] = playerTurn.sign
                    break
                else:
                    print("Enter in untaken position")
            else:
                print("Enter valid X and Y numbers")
        return

    def clear_board(self):
        self.currentState = [['.'] * 3 for i in range (3)]
        return

    def print_board(self):
        for i in range(3):
            for j in range(3):
                print(self.currentState[i][j], end =" ")
            print()
        return
    
    def quit_game(self):
        if(self.player1.wins > self.player2.wins):
            print(self.player1.name, "Wins Total with total wins of ", self.player1.wins)
        elif(self.player1.wins < self.player2.wins):
            print(self.player1.name, "Wins Total with total wins of ", self.player1.wins)
        else:
            print("Game ends in Draw")    
        print("Game Ending .....")
        return
    
    def check_row(self):
        for i in range (3):
            if self.currentState[i][0] == self.currentState[i][1] == self.currentState[i][2]:
                return self.currentState[i][0]
            else:
                return 0

    def check_column(self):
        for i in range (3):
            if self.currentState[0][i] == self.currentState[1][i] == self.currentState[2][i]:
                return self.currentState[0][i]
            else:
                return 0

    def check_diagonl(self):
        if (self.currentState[0][0] == self.currentState[1][1] == self.currentState[2][2]) or (self.currentState[0][2] == self.currentState[1][1] == self.currentState[2][0]):
            return self.currentState[1][1]

    def check_win(self):
        rWin = self.check_row()
        cWin = self.check_column()
        dWin = self.check_diagonl()
        if rWin:
            return self.map(rWin)
        if cWin:
            return self.map(cWin)
        if dWin:
            return self.map(dWin)
        return 0

    def game_sequence(self):
        while True:  
            self.clear_board()  
            while True:
                self.set_board(self.player1)
                self.print_board()
                if self.check_win():
                    break
                self.set_board(self.player2)
                self.print_board()
                if self.check_win():
                    break
            c = input("do you want another game (y or n): ")
            if c == 'n':
                break
        return
    
    def map(self,c):
        if c =='x':
            self.player1.update_wins()
            print(self.player1.name,"Won")
            return 1
        elif c == 'o':
            self.player2.update_wins()
            print(self.player2.name,"Won")
            return 1
        else:
            return 0

    def start_game(self):
        finish = 0
        print("X-O player 1 -> X | player 2 -> O")
        self.game_sequence()
        self.quit_game()        
        return
    
    @staticmethod
    def validify(number):
        if 0 < number < 4:
            return 1
        else:
            return 0


    

class player:
    def __init__(self, name, sign):
        self.name = name
        self.sign = sign
        self._wins = 0

    def update_wins(self):
        self._wins+=1

    @property
    def wins(self):
        return self._wins

player1 = player('ahmed','x')
player2 = player('body','o')
myboard = board(player1,player2)
myboard.start_game()


