from typing import Self

class Player:
  def __init__(self: Self, name: str):
    self.name = name
    self.account_balance = 0