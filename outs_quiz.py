
import random

ranks = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
suits = ['Spade', "Club", "Heart", "Diamond"]

hand_rankings = ["Straight Flush", "Four of a Kind", "Full House", "Flush", "Straight", "Three of a Kind", "Two Pair", "One Pair", "High Card"]


# -----------------------------------------------------------------------------------
# Hand Rankings
# -----------------------------------------------------------------------------------

def determine_high_card(cards: list):
    highest_card = 0
    for card in cards:
        card = card.split(" ")
        card_rank = card[1]
        for i in range (0, len(ranks)):
            if card_rank == ranks[i] and i > highest_card:
                highest_card = i
    
    return ranks[highest_card]

def determine_pair(cards: list):
    highest_pair = None
    seen_cards = set()

    for card in cards:
        card = card.split(" ")
        card_rank = card[1]
        if card_rank in seen_cards:
            if highest_pair == None or card_rank > highest_pair:
                highest_pair = card_rank
    
        seen_cards.add(card_rank)
    
    return highest_pair



# -----------------------------------------------------------------------------------
# Base
# -----------------------------------------------------------------------------------

def create_deck():
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append(suit + " " + rank)
    return deck

def draw_random_card(deck: list):
    
    random_card = deck[random.randint(0, len(deck) - 1)]
    deck.remove(random_card)
    return random_card


def create_situation(deck):
    my_hand = []
    enemy_hand = []
    turn = []

    my_hand.append(draw_random_card(deck))
    my_hand.append(draw_random_card(deck))

    enemy_hand.append(draw_random_card(deck))
    enemy_hand.append(draw_random_card(deck))

    turn.append(draw_random_card(deck))
    turn.append(draw_random_card(deck))
    turn.append(draw_random_card(deck))
    turn.append(draw_random_card(deck))

    print(my_hand)
    print(enemy_hand)
    print(turn)

def get_user_input():
    pass


# -----------------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------------

def main():

    #deck = create_deck()
    #create_situation(deck)

    print(determine_pair(['Diamond K', 'Heart 4', 'Club 4', 'Heart K']))

if __name__ == "__main__":
    main()