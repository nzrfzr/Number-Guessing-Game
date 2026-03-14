import random as r 

class NumGuess():
    def __init__(self):
        self.max = 100
        self.min = 0
        self.target = r.randint(0,self.max)
        self.gamerun = True

