# 001 - Monolith

My first crack at the game was attempting to over-engineer with model classes and layers of abstraction. While it will ultimately increase reusability and provide workspace cleanliness it was causing a hinderence on progres to get to a first working game. In lieu of this I have decided to go with the monolithic approach and keep everything in one class, largely in a single function. This has worked to get to a working game but the various conditional logic causes nesting which decreases the readability and increases chance for bugs and trouble testing.

Next steps will be to further reduce the complexity of the nesting and to increase the prettiness when printing to the console.

## Current output

```terminal
~~ python src/main.py

    -----------------------
    | Player | 12     |
    | ['2', 'Q']            |
    -----------------------


    -----------------------
    | Dealer | 10     |
    | ['9', 'A']            |
    -----------------------

Would you like to hit (h) or stay (s)?h

    -----------------------
    | Player | 18     |
    | ['2', 'Q', '6']            |
    -----------------------

Would you like to hit (h) or stay (s)?s
It's a draw, no money lost
Would you like to continue? (y/n)n
Player current balance is: 1000
```
