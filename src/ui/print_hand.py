from typing import List

from rich.align import Align
from rich.columns import Columns
from rich.console import Console, Group
from rich.panel import Panel

WINDOW_WIDTH = 36

def _build_player_panel(who: str, hand_total: int, hand: List[str]) -> Panel:
    player_group = Group(
        Align.center(str(hand)),
        Align.center(str(hand_total))
    )
    return Panel(player_group, title=who, width=WINDOW_WIDTH)

def print_hand(console: Console,
               player_hand_total: int, player_hand: List[str],
               dealer_hand_total: int, dealer_hand: List[str]) -> None:
    player_panel = _build_player_panel(who="Player", hand_total=player_hand_total, hand=player_hand)
    dealer_panel = _build_player_panel(who="Dealer", hand_total=dealer_hand_total, hand=dealer_hand)
    columns = Columns([player_panel, dealer_panel])

    board = Panel(columns, title="Blackjack", width=WINDOW_WIDTH * 2 + 10)
    console.print(board)
