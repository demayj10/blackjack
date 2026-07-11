from src.models.card import Card, Rank


class TestCard:
  def test_str_ace(self) -> None:
    card: Card = Card(Rank.A)
    assert str(card) == "A"

  def test_str(self) -> None:
    card: Card = Card(Rank.THREE)
    assert str(card) == "THREE"


  def test_ace_value(self) -> None:
    card: Card = Card(Rank.A)
    assert card.value == 1

  def test_normal_card_value(self) -> None:
    card: Card = Card(Rank.SIX)
    assert card.value == 6

  def test_face_card_value(self) -> None:
    card: Card = Card(Rank.J)
    assert card.value == 10

  def test_name(self) -> None:
    card: Card = Card(Rank.TWO)
    assert card.name == "TWO"