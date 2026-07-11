import random
from typing import List, Self

from models.card import Card, Rank


class Deck:
  def __init__(self: Self):
    self.deck: List[Card] = self._build_deck()
    self.discard: List[Card] = []


  def __str__(self: Self) -> str:
    cards = ", ".join(str(card) for card in self.deck).strip()
    return f"[{cards}]"


  def __len__(self: Self) -> int:
    return len(self.deck)


  def _build_deck(self: Self) -> List[Card]:
    return [Card(rank) for rank in Rank for _ in range(4)]


  def shuffle(self: Self) -> None:
    random.shuffle(self.deck)


  def draw(self: Self) -> Card:
    card: Card = self.deck.pop(0)
    self.discard.append(card)
    if not len(self.deck):
      self._reset_deck()
    return card


  def _reset_deck(self: Self) -> None:
    self.deck = self.discard
    self.discard = []
    self.shuffle()
