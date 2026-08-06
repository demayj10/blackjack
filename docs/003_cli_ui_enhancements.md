# 003 - Cli UI Enhancements

The current UI is basic and not very nice to look at. It is a bit scattered and not well formatted. To improve things I will tighten up the structure of the player hand output. I also need to add spacing to make things more readable in a wall of text.

## Current output

```terminal
    -----------------------
    | Player | 12     |
    | ['2', 'Q']            |
    -----------------------


    -----------------------
    | Dealer | 10     |
    | ['9', 'A']            |
    -----------------------
```

## Improved output

The improved box has enough space to hold a full hand of cards without the werid boundary cut offs.

```terminal
╭────────────────────────────────── Blackjack ───────────────────────────────────╮
│ ╭───────────── Player ─────────────╮ ╭───────────── Dealer ─────────────╮      │
│ │            ['8', 'A']            │ │            ['J', '3']            │      │
│ │                9                 │ │                13                │      │
│ ╰──────────────────────────────────╯ ╰──────────────────────────────────╯      │
╰────────────────────────────────────────────────────────────────────────────────╯
Would you like to hit (h) orhstay (s)?
╭────────────────────────────────── Blackjack ───────────────────────────────────╮
│ ╭───────────── Player ─────────────╮ ╭───────────── Dealer ─────────────╮      │
│ │         ['8', 'A', 'J']          │ │            ['J', '3']            │      │
│ │                19                │ │                13                │      │
│ ╰──────────────────────────────────╯ ╰──────────────────────────────────╯      │
╰────────────────────────────────────────────────────────────────────────────────╯
Would you like to hit (h) or stay (s)?s
╭────────────────────────────────── Blackjack ───────────────────────────────────╮
│ ╭───────────── Player ─────────────╮ ╭───────────── Dealer ─────────────╮      │
│ │         ['8', 'A', 'J']          │ │         ['J', '3', 'J']          │      │
│ │                19                │ │                23                │      │
│ ╰──────────────────────────────────╯ ╰──────────────────────────────────╯      │
╰────────────────────────────────────────────────────────────────────────────────╯
Dealer bust with [23]: [['J', '3', 'J']]
Would you like to continue? (y/n)n
Player current balance is: 1050
```