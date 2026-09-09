from typing import Dict, Set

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

def get_card_value(card: str, hand_total: int) -> int:
    if card == "A":
        # If adding 11 would bust the hand, count Ace as 1
        if hand_total + 11 > 21:
            return 1
        else:
            return 11
    return 10 if card in FACE_CARDS else CARDS[card]
