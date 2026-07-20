import random
from typing import Dict, List, Set

CARDS: Dict[str] = {
    "A": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 11,
    "Q": 12,
    "K": 13
}

FACE_CARDS: Set[str] = ("J", "Q", "K")

def print_hand(who: str, hand_total: int, hand: List[str]) -> None:
    print(f"""
    -----------------------
    | {who} | {hand_total}     |
    | {hand}            |
    -----------------------
""")

def main():
    # Setup the cards
    vegas_shoe: List[str] = [card for card in [card for card in CARDS for _ in range(4)] for _ in range(5)]
    discard: List[str] = []
    random.shuffle(vegas_shoe)

    # Init player
    current_balance: int = 1000
    curr_player_hand: List[str] = []
    curr_player_hand_total: int = 0

    # Init dealer
    curr_dealer_hand: List[str] = []
    curr_dealer_hand_total: int = 0

    player_continue = "y"

    # Game loop
    while current_balance > 0 and player_continue == "y":
        is_finished = False
        if len(vegas_shoe) < 15:
            vegas_shoe.append(discard)
            random.shuffle(vegas_shoe)
            print("Deck reshuffled")

        # Init deal
        for _ in range(2):
            pcard = vegas_shoe.pop()
            if pcard in FACE_CARDS:
                curr_player_hand_total += 10
            else:
                curr_player_hand_total += CARDS[pcard]
            curr_player_hand.append(pcard)

            dcard = vegas_shoe.pop()
            if dcard in FACE_CARDS:
                curr_dealer_hand_total += 10
            else:
                curr_dealer_hand_total += CARDS[dcard]
            curr_dealer_hand.append(dcard)

        # Print init hands
        print_hand("Player", curr_player_hand_total, curr_player_hand)
        print_hand("Dealer", curr_dealer_hand_total, curr_dealer_hand)

        user_input: str = input("Would you like to hit (h) or stay (s)?")
        while user_input == "h" and curr_player_hand_total < 21:
            # Hit -- draw a card
            pcard = vegas_shoe.pop()
            if pcard in FACE_CARDS:
                curr_player_hand_total += 10
            else:
                curr_player_hand_total += CARDS[pcard]
            curr_player_hand.append(pcard)

            if curr_player_hand_total >= 21:
                if curr_player_hand_total > 21:
                    print(f"Player busts with {curr_player_hand_total}: [{curr_player_hand}]")
                    is_finished = True
                    current_balance -= 50
                else:
                    print_hand("Player", curr_player_hand_total, curr_player_hand)
            else:
                print_hand("Player", curr_player_hand_total, curr_player_hand)
                user_input: str = input("Would you like to hit (h) or stay (s)?")

        if not is_finished:
            # Player stays -- doesn't take a card
            # Dealer draws automatically until over 16 or bust
            while curr_dealer_hand_total < 16:
                dcard = vegas_shoe.pop()
                if dcard in FACE_CARDS:
                    curr_dealer_hand_total += 10
                else:
                    curr_dealer_hand_total += CARDS[dcard]
                curr_dealer_hand.append(dcard)

            # Determine outcome
            if curr_dealer_hand_total >= 21:
                # Dealer hits 21
                if curr_dealer_hand_total == 21:
                    if curr_player_hand_total == 21:
                        print("Its a draw, both players have 21. No money lost")
                    else:
                        print("Dealer wins with 21")
                        # TODO dynamic bet input
                        current_balance -= 50
                # Dealer busts
                elif curr_dealer_hand_total > 21:
                    print(f"Dealer bust with {curr_dealer_hand_total}: [{str(curr_dealer_hand)}]")
                    current_balance += 50
            elif curr_player_hand_total > curr_dealer_hand_total:
                print(f"Player's {curr_player_hand_total} beats dealer's {curr_dealer_hand_total}")
                current_balance += 50
            elif curr_player_hand_total < curr_dealer_hand_total:
                print(f"Dealers's {curr_dealer_hand_total} beats player's {curr_player_hand_total}")
                current_balance -= 50
            else:
                print("It's a draw, no money lost")


        player_continue = input("Would you like to continue? (y/n)")

        # Clear the hands
        curr_player_hand_total = 0
        curr_player_hand = []
        curr_dealer_hand_total = 0
        curr_dealer_hand = []

    print(f"Player current balance is: {current_balance}")

if __name__ == "__main__":
    main()
