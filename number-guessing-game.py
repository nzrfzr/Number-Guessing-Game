import random as r 

class NumGuess():
    def __init__(self):
        self.max = 100
        self.min = 0
        self.target = r.randint(0,self.max)
        self.gamerun = True

    def compare(self,guess):
        if guess < self.target:
            if guess >= self.min:
                self.min = guess
            
            return "Jawabanmu lebih kecil dari target!"

        elif guess > self.target:
            if guess <= self.max:
                self.max = guess
            
            return "Jawabanmu lebih besar dari target!"
        
        else:
            self.gamerun = False
            return "!!!!!!!!!!!!!! Jawabannya benar !!!!!!!!!!!!!"
            
    
