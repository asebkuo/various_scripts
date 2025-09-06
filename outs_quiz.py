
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

# MAKE SURE THIS WORKS.
def determine_pair(cards: list):
    highest_pair = None
    seen_cards = set()

    for card in cards:
        card = card.split(" ")
        card_rank = card[1]
        if card_rank in seen_cards:
            if highest_pair == None or compare_ranks(card_rank, highest_pair):
                highest_pair = card_rank
    
        seen_cards.add(card_rank)
    
    return highest_pair

def determine_two_pair(cards: list):
    highest_two_pair = None
    pairs = set()
    seen_cards = set()

    for card in cards:
        card = card.split(" ")
        card_rank = card[1]
        if card_rank in seen_cards:
            pairs.add(card_rank)
        seen_cards.add(card_rank)

    # Must have at least two pairs
    if len(pairs) < 2:
        return None

    top_1_pair = None
    top_2_pair = None
    for pair in pairs:
        if top_1_pair == None or compare_ranks(pair, top_1_pair):
            top_1_pair = pair
        elif top_2_pair == None or compare_ranks(pair, top_2_pair):
            top_2_pair = pair
    
    return [top_1_pair, top_1_pair, top_2_pair, top_2_pair]
    
# -----------------------------------------------------------------------------------
# Base
# -----------------------------------------------------------------------------------

def compare_ranks(rank_a, rank_b):
    
    a_i = 0
    b_i = 0

    for i in range (0, len(ranks)):
        if ranks[i] == rank_a:
            a_i = i
        if ranks[i] == rank_b:
            b_i = i
    
    if a_i > b_i:
        return True
    return False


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
# Testcases
# -----------------------------------------------------------------------------------

def test_two_pair():
    

    result_1 = determine_two_pair(['Diamond J', "Club J", 'Diamond 2', 'Heart 2'])
    print("Expected: ['J', 'J', '2', '2]")
    print("Actual: " + str(result_1))

        

def run_test_cases():
    test_two_pair()
# -----------------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------------

def main():

    #deck = create_deck()
    #create_situation(deck)
    
    run_test_cases()

if __name__ == "__main__":
    main()