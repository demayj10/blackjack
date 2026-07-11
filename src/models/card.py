from enum import Enum
from typing import Self


class Rank(Enum):
  A = 1
  TWO = 2
  THREE = 3
  FOUR = 4
  FIVE = 5
  SIX = 6
  SEVEN = 7
  EIGHT = 8
  NINE = 9
  TEN = 10
  J = 11
  Q = 12
  K = 13

class Card:
  def __init__(self: Self, rank: Rank) -> None:
    self.rank = rank


  def __str__(self: Self) -> str:
    return str(self.rank.name)


  @property
  def value(self: Self) -> int:
    if self.rank.value > 10:
      return 10
    return self.rank.value

  @property
  def name(self: Self) -> str:
    return self.rank.name
