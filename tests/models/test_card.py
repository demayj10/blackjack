from src.models.card import Rank, Card

class TestCard:
  def test_ace_value(self) -> None:
    card: Card = Card(Rank.A)
    assert card.value == 1

  def test_normal_card_value(self) -> None:
    card: Card = Card(Rank.SIX)
    assert card.value == 6

  def test_face_card_value(self) -> None:
    card: Card = Card(Rank.J)
    assert card.value == 10