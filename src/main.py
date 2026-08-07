import random
from typing import Dict, List, Set, Tuple

from rich.align import Align
from rich.columns import Columns
from rich.console import Console, Group
from rich.panel import Panel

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

def build_player_panel(who: str, hand_total: int, hand: List[str]) -> Panel:
    player_group = Group(
        Align.center(str(hand)),
        Align.center(str(hand_total))
    )
    return Panel(player_group, title=who, width=WINDOW_WIDTH)


def print_hand(console: Console,
               player_hand_total: int, player_hand: List[str],
               dealer_hand_total: int, dealer_hand: List[str]) -> None:
    # Create group for player
    player_panel = build_player_panel(who="Player", hand_total=player_hand_total, hand=player_hand)
    dealer_panel = build_player_panel(who="Dealer", hand_total=dealer_hand_total, hand=dealer_hand)
    columns = Columns([player_panel, dealer_panel])

    board = Panel(columns, title="Blackjack", width=WINDOW_WIDTH * 2 + 10)
    console.print(board)


def get_card_value(card: str) -> int:
    if card in FACE_CARDS:
        return 10
    return CARDS[card]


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


def get_validated_input(console: Console, prompt: str, valid_inputs: Tuple[str]) -> str:
    user_input: str = input(prompt)
    while user_input not in valid_inputs:
        console.print("Invalid input. Please try again.")
        user_input = input(prompt)
    return user_input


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
            if dealer_hand_total == BLACK_JACK:
                # Dealer hits 21
                if player_hand_total == BLACK_JACK:
                    console.print("Its a draw, both players have 21. No money lost")
                else:
                    console.print("Dealer wins with 21")
                    # TODO dynamic bet input
                    current_balance -= 50
                # Dealer busts
            elif dealer_hand_total > BLACK_JACK:
                console.print(f"Dealer bust with [{dealer_hand_total}]: [{str(dealer_hand)}]")
                current_balance += 50
            elif player_hand_total > dealer_hand_total:
                console.print(f"Player's [{player_hand_total}] beats dealer's [{dealer_hand_total}]")
                current_balance += 50
            elif player_hand_total < dealer_hand_total:
                console.print(f"Dealers's [{dealer_hand_total}] beats player's [{player_hand_total}]")
                current_balance -= 50
            else:
                console.print("It's a draw, no money lost")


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
