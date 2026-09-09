import random
from typing import Dict, List, Set

from rich.console import Console

from src.supplier import get_card_value, get_outcome, get_validated_input
from src.ui import print_hand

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

BLACK_JACK = 21
DEALER_MIN = 16
WINDOW_WIDTH = 36

FACE_CARDS: Set[str] = ("J", "Q", "K")


def deal_card(deck: List[str], curr_hand_total: int, curr_hand: List[str]) -> int:
    card = deck.pop()
    curr_hand_total += get_card_value(card=card)
    curr_hand.append(card)
    return curr_hand_total


def reshuffle_deck(console: Console, deck: List[str], discard: List[str]) -> None:
    deck.extend(discard)
    discard.clear()
    random.shuffle(deck)
    console.print("Deck reshuffled")


def main():
    console = Console()
    # Setup the cards
    vegas_shoe: List[str] = [card for card in [card for card in CARDS for _ in range(4)] for _ in range(5)]
    discard: List[str] = []
    random.shuffle(vegas_shoe)

    # Init player
    current_balance: int = 1000
    player_hand: List[str] = []
    player_hand_total: int = 0

    # Init dealer
    dealer_hand: List[str] = []
    dealer_hand_total: int = 0

    player_continue: str = "y"

    # Game loop
    while current_balance > 0 and player_continue == "y":
        is_finished: bool = False
        reshuffle_deck(console, vegas_shoe, discard) if len(vegas_shoe) < 15 else None

        # Init deal
        for _ in range(2):
            player_hand_total = deal_card(deck=vegas_shoe, curr_hand_total=player_hand_total, curr_hand=player_hand)
            dealer_hand_total = deal_card(deck=vegas_shoe, curr_hand_total=dealer_hand_total, curr_hand=dealer_hand)

        # Print init hands
        print_hand(console, player_hand_total, player_hand, dealer_hand_total, dealer_hand)

        user_input: str = get_validated_input(console, "Would you like to hit (h) or stay (s)?", ("h", "s"))
        while user_input == "h" and player_hand_total < BLACK_JACK:
            # Hit -- draw a card
            player_hand_total = deal_card(deck=vegas_shoe, curr_hand_total=player_hand_total, curr_hand=player_hand)

            if player_hand_total > BLACK_JACK:
                console.print(f"Player busts with {player_hand_total}: [{player_hand}]")
                is_finished = True
                current_balance -= 50
            elif player_hand_total == BLACK_JACK:
                print_hand(console, player_hand_total, player_hand, dealer_hand_total, dealer_hand)
            else:
                print_hand(console, player_hand_total, player_hand, dealer_hand_total, dealer_hand)
                user_input = get_validated_input(console, "Would you like to hit (h) or stay (s)?", ("h", "s"))

        if not is_finished:
            # Player stays -- doesn't take a card
            # Dealer draws automatically until over 16 or bust
            while dealer_hand_total < DEALER_MIN:
                dealer_hand_total = deal_card(deck=vegas_shoe, curr_hand_total=dealer_hand_total, curr_hand=dealer_hand)

            print_hand(console, player_hand_total, player_hand, dealer_hand_total, dealer_hand)

            # Determine outcome
            current_balance = get_outcome(console, player_hand_total, dealer_hand_total, dealer_hand)

        player_continue: str = get_validated_input(console, "Would you like to continue? (y/n)", ("y", "n"))

        # Clear the hands
        discard.extend(player_hand)
        discard.extend(dealer_hand)

        player_hand_total: int = 0
        player_hand.clear()

        dealer_hand_total: int = 0
        dealer_hand.clear()

    console.print(f"Player current balance is: {current_balance}")

if __name__ == "__main__":
    main()
