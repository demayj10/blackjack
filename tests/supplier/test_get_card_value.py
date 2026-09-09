from src.supplier.get_card_value import get_card_value


def test_get_card_value_face_card():
    assert get_card_value("J", 10) == 10
    assert get_card_value("Q", 10) == 10
    assert get_card_value("K", 10) == 10

def test_get_card_value_number_card():
    assert get_card_value("2", 10) == 2
    assert get_card_value("10", 10) == 10

def test_get_card_value_ace():
    assert get_card_value("A", 10) == 11
    assert get_card_value("A", 11) == 1
