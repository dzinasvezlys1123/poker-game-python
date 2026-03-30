class Card:
    Card_Values = {"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":11,"Q":12,"K":13,"A":14}
    def __init__ (self,suit,number):
        self.Color = "Black" if suit in ("♤","♧") else "Red"
        self.Suit = suit
        self.Number = number
        self.Value = self.Card_Values[number]
    def __repr__(self):

        return "{}{}".format(self.Number,self.Suit)