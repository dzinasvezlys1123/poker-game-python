class Hand:
    def __init__(self):
        self.CardsInHand = []
    def SeeHand(self):
        if not self.CardsInHand:
            return []
        else:
            return self.CardsInHand
    
class Player:
    def __init__ (self,name):
        self.Name = name
        self.hand = Hand()