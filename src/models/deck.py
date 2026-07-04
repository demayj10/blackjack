from typing import Self, List
from models.card import Rank, Card
import random


class Deck:
  def __init__(self: Self):
    self.deck: List[Card] = self._build_deck()
    self.discard: List[Card] = []


  def __str__(self: Self) -> str:
    cards = ", ".join(str(card) for card in self.deck).strip()
    return f"[{cards}]"

  def _build_deck(self: Self) -> List[Card]:
    return [Card(rank) for rank in Rank for _ in range(4)]


  def shuffle(self: Self) -> None:
    random.shuffle(self.deck)

  
  def pop(self: Self) -> Card:
    card: Card = self.deck.pop()
    self.discard.append(card)
    if not len(self.deck):
      self._reset_deck()
    return card
  
  
  def _reset_deck(self: Self) -> None:
    self.deck = self.discard()
    self.shuffle()
