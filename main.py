from table import Table
from player import Player

player1 = Player("player1")
player2 = Player("player2")
player3 = Player("player3")

newTable = Table()
newTable.CreateCards()
newTable.FiveCards()
newTable.GiveCards(player1,player2,player3)

print(f"{player1.Name} Hand: {newTable.player_full_hand(player1)}")
print(f"{player2.Name} Hand: {newTable.player_full_hand(player2)}")
print(f"{player3.Name} Hand: {newTable.player_full_hand(player3)}")
print(newTable.find_winner(player1,player2,player3))