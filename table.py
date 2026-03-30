import random
from card import Card


class Table:
    def __init__ (self):
        self.cards = []
        self.fivecards = []
        self.players = []

    def CreateCards(self):
        suits = ["♤","♡","♢","♧"]
        numbers = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
        for suit in suits:
              for number in numbers:
                  self.cards.append(Card(suit,number))
    def ShowCards(self):
        for card in self.cards:
            print(f"{card.Suit} {card.Number}")
    def TwoCards(self,player):
        for i in range(2):
            card = random.choice(self.cards)
            player.hand.CardsInHand.append(card)
            self.cards.remove(card)
    def FiveCards(self):
        for i in range(5):
            card = random.choice(self.cards)
            self.fivecards.append(card)
            self.cards.remove(card)
          
    def GiveCards(self,*players):
        for player in players:
            self.players.append(player)
            self.TwoCards(player)
   
    def SeeTableCards(self):
        print(self.fivecards)

    def Show_Hands_And_Table_Cards(self):
        for player in self.players:
            playerHand = player.hand.SeeHand()
            TableCards = self.SeeTableCards()
            print("{} {}".format(playerHand,TableCards))
    def player_full_hand(self,player):
        fullhand = player.hand.CardsInHand + self.fivecards
        return fullhand
    
    def count_values(self,cards):
            value_count = {2:0,3:0,4:0,5:0,6:0, 7:0, 8:0, 9:0, 10:0, 11:0, 12:0, 13:0, 14:0}
            for card in cards:
                value_count[card.Value] += 1
            return value_count
    def count_suits(self,cards):
        suit_count = {"♤":0,"♡":0,"♢":0,"♧":0}
        for card in cards:
            suit_count[card.Suit] += 1
        return suit_count
    def value_to_str(self,value):
        value_to_str = {2:"2",3:"3",4:"4",5:"5",6:"6",7:"7",8:"8",9:"9",10:"10",11:"J",12:"Q",13:"K",14:"A"}
        return value_to_str[value]
    def has_high_card(self, player):
        fullhand = self.player_full_hand(player)
        highcard = max(fullhand, key=lambda card: card.Value)
        kickers = [card for card in fullhand if card.Value != highcard.Value]
        kickers.sort(key=lambda card:card.Value,reverse=True)
        return [highcard] + kickers[:4]
    
    def has_one_pair(self,player):
        fullhand = self.player_full_hand(player) 
        value_count = self.count_values(fullhand)
        onepair = []
        for card_value, count in value_count.items():
            if count == 2:
                for card in fullhand:
                    if card.Value == card_value:
                        onepair.append(card)
                        pair_value = onepair[0].Value
                        kickers = [card for card in fullhand if card.Value != pair_value]
                        kickers.sort(key=lambda card: card.Value, reverse=True)
        if len(onepair) == 2:
            return onepair + kickers[:3]
        



    def has_two_pair(self,player):
        pairs = []
        fullhand = self.player_full_hand(player) 
        value_count = self.count_values(fullhand)
        for card_value, count in value_count.items():
            if count == 2:
                for card in fullhand:
                    if card.Value == card_value:
                        pairs.append(card)
        if len(pairs) == 4:
            pair_values = {card.Value for card in pairs}
            kickers = [card for card in fullhand if card.Value not in pair_values]
            kicker = max(kickers,key=lambda card: card.Value)
            pairs.sort(key=lambda card: card.Value,reverse=True)
            return pairs + [kicker]
        elif len(pairs) == 6:
            pairs.sort(key=lambda card:card.Value,reverse=True)
            pair_values = {card.Value for card in pairs}
            kickers = [card for card in fullhand if card.Value not in pair_values]
            kicker = max(kickers,key=lambda card: card.Value)
            pairs.sort(key=lambda card: card.Value,reverse=True)
            return pairs[:4] + [kicker]

    def has_three_of_a_kind(self,player):
        fullhand = self.player_full_hand(player) 
        value_count = self.count_values(fullhand)
        cards = []
        for card_value, count in value_count.items():
            if count == 3:
                for card in fullhand:
                    if card.Value == card_value:
                        cards.append(card)
        if len(cards) == 3:
            cards_values = {card.Value for card in cards}
            kickers = [card for card in fullhand if card.Value not in cards_values]
            kickers.sort(key=lambda card: card.Value,reverse=True)
            return cards + kickers[:2]
    def has_four_of_a_kind(self,player):
        fullhand = self.player_full_hand(player) 
        value_count = self.count_values(fullhand)
        cards = []
        for card_value, count in value_count.items():
            if count == 4:
                for card in fullhand:
                    if card.Value == card_value:
                        cards.append(card)
        cards_values = {card.Value for card in cards}
        kickers = [card for card in fullhand if card.Value not in cards_values]
        kickers.sort(key=lambda card: card.Value, reverse=True)
        if cards:
            return cards + kickers[:1]
    def has_straight(self,player):
        fullhand = self.player_full_hand(player) 
        values = []
        consecutive = []
        straight = []
        i = 0
        
        for card in fullhand:
            values.append(card.Value)
        sortedValues = sorted(set(values))
        for value in sortedValues:
            if not consecutive:
                consecutive.append(value)
            elif value == consecutive[i] + 1:
                consecutive.append(value)
                i += 1
            elif value != consecutive[i] + 1 and len(consecutive) < 3:
                i = 0
                consecutive = [value]
                if value == consecutive[i] + 1:
                    i = 0
                    consecutive.append(value)
                    i += 1
        
        if len(consecutive) == 5:
            for card in fullhand:
                for value in consecutive:
                    if card.Value == value and card.Value not in [c.Value for c in straight]:
                        straight.append(card)
                        
                        
            return straight
        elif len(consecutive) > 5:
            weaker_values = len(consecutive) - 5
            while weaker_values != 0:
                consecutive.pop(0)
                weaker_values -= 1
            for card in fullhand:
                for value in consecutive:
                    if card.Value == value and value not in [c.Value for c in straight]:
                        straight.append(card)
                        
            return straight
        
    def has_flush(self,player):
        fullhand = self.player_full_hand(player) 
        suit_count = self.count_suits(fullhand)
        for suit,count in suit_count.items():
                if count >= 5:
                    cards = []
                    for card in fullhand:
                        if card.Suit == suit:
                            cards.append(card)
                    cards.sort(key=lambda card: card.Value,reverse=True)

                    return cards[:5]
    def has_fullhouse(self,player):
        fullhand = self.player_full_hand(player)
        value_count = self.count_values(fullhand)
        fullhouse = []
        best_three = 0
        best_pair = 0
        three_of_a_kind_count = 0
        for value, count in value_count.items():
            if count == 3:
                three_of_a_kind_count += 1
                if three_of_a_kind_count == 2:
                    if value > best_three:
                        best_pair = best_three
                        best_three = value
                else:
                    best_three = value
    
            elif count == 2:
                if value > best_pair:
                    best_pair = value
        if three_of_a_kind_count == 2:
                best_pair_count = 1
                for card in fullhand:
                    if card.Value == best_three:
                        fullhouse.append(card)
                    elif card.Value == best_pair and best_pair_count != 3:
                        fullhouse.append(card)
                        best_pair_count += 1
        elif three_of_a_kind_count == 1: 
            for card in fullhand:
                if card.Value == best_three:
                    fullhouse.append(card)
                elif card.Value == best_pair:
                    fullhouse.append(card)
        if len(fullhouse) == 5:

            return fullhouse
    def has_straight_flush(self,player):
            straight = self.has_straight(player)
            if straight:
                suit_count = self.count_suits(straight)
                for suit,count in suit_count.items():
                    if count == 5:

                        return straight
            else:
                pass
    def has_royal_flush(self,player):
        straight_flush = self.has_straight_flush(player)
        if straight_flush != None:
            if "A" in [c.Number for c in straight_flush] :
                return straight_flush

    def evaluate_hand(self,player):
        hand_checks = [
        (self.has_royal_flush, 10, "Royal Flush"),
        (self.has_straight_flush, 9,"Straight Flush"),
        (self.has_four_of_a_kind, 8,"Four Of A Kind"),
        (self.has_fullhouse, 7,"Full House"),
        (self.has_flush,6,"Flush"),
        (self.has_straight, 5,"Straight"),
        (self.has_three_of_a_kind, 4,"Three Of A Kind"),
        (self.has_two_pair, 3, "Two Pairs"),
        (self.has_one_pair, 2,"One Pair"),
        (self.has_high_card, 1, "High Card")
]

        for hand_func,rank,hand_name in hand_checks:
            result = hand_func(player)
            if result: 
                print(f"Rank, result: {rank},{result}")
                return (rank, result,hand_name, player.Name)
    def find_winner(self,*players):
        hands = []
        ties = []
        true_ties = []
        for player in players:
            hand_rank = self.evaluate_hand(player)
            hands.append(hand_rank)
        strongest_rank = hands[0]
        for rank in hands:
            if rank[0] > strongest_rank[0]:
                strongest_rank = rank
                
        for hand in hands:
            if hand[0] == strongest_rank[0]:
                ties.append(hand)
        
        if len(ties) == 1:
            return "Winner: {}{}".format(strongest_rank[3],strongest_rank[1])
        
       
        players_hand_values = []
        players_names = []
        for hand in ties:
            cards = hand[1]
            players_name = hand[3]
            if hand[0] == 1:
                value_list = sorted([card.Value for card in cards], reverse=True)
            else:
                value_list = [card.Value for card in cards] 
            
            players_hand_values.append(value_list)
            players_names.append(players_name)
            
        print(players_hand_values)
        strongest_hand = players_hand_values[0]
        strongest_name = players_names[0]
        
        if len(ties) > 1:
            
        
            for i in range(1,len(players_hand_values)):
                current_hand = players_hand_values[i]
                current_name = players_names[i]
                
                for x in range(5):
                    if current_hand[x] > strongest_hand[x]:
                        strongest_hand = current_hand
                        strongest_name = current_name
                        break
                    elif current_hand[x] < strongest_hand[x]:
                        break
            for i in range(0,len(players_hand_values)):
                current_hand = players_hand_values[i]
                current_name = players_names[i]
                t=0
                for x in range(5):
                    if current_hand[x] == strongest_hand[x]:
                        t+=1
                        if t==5:
                            true_ties.append([current_name,current_hand])
                    else:
                        break
            if len(true_ties) > 1:
                return "Tie between: {}".format(true_ties)
            else:
                return "Winner: {} {}".format(strongest_name,strongest_hand)