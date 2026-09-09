from typing import List

from rich.console import Console

BLACK_JACK = 21

def get_outcome(console: Console,
                player_hand_total: int,
                dealer_hand_total: int, dealer_hand: List[str],
                current_balance: int) -> int:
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
        console.print(f"Dealer's [{dealer_hand_total}] beats player's [{player_hand_total}]")
        current_balance -= 50
    else:
        console.print("It's a draw, no money lost")
    return current_balance
