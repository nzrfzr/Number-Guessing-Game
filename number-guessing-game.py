import random as r
import os 

class NumGuess():
    def __init__(self,range):
        self.range = range
        self.target = r.randint(0,range)
        self.life = 5
        self.score = 100