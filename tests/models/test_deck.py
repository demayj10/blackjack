from typing import List

from src.models.card import Card, Rank
from src.models.deck import Deck


class TestDeck:
  def test_str(self) -> None:
    deck: Deck = Deck()

    assert len(deck) == 52
    assert not len(deck.discard)
    assert str(deck).startswith("[A, A, A, A, TWO, TWO, TWO")

  def test_len(self) -> None:
    deck: Deck = Deck()

    assert len(deck) == len(deck.deck)

  def test_shuffle(self) -> None:
    deck: Deck = Deck()
    other_deck: List[Card] = deck.deck.copy()

    assert deck.deck == other_deck

    deck.shuffle()

    assert deck.deck != other_deck

  def test_draw_nonempty(self) -> None:
    deck: Deck = Deck()

    assert len(deck) == 52
    assert not len(deck.discard)

    card: Card = deck.draw()
    assert card.name == Rank.A.name
    assert len(deck) == 51
    assert len(deck.discard) == 1

  def test_draw_empty(self) -> None:
    deck: Deck = Deck()

    for _ in range(51):
      deck.draw()

    assert len(deck) == 1
    assert len(deck.discard) == 51

    _ = deck.draw()

    assert len(deck) == 52
    assert not len(deck.discard)
