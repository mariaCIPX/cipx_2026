# Traditional Mahjong Game

## 1. Project Overview

This project is a two-player, Python-based Mahjong-style game using **Dot tiles**. One player is human-controlled and the other is computer-controlled.

- **Human player:** enters choices and selects game actions.
- **Computer player:** draws tiles, evaluates its hand, claims eligible discards, and chooses tiles to discard.

The project demonstrates Python lists and dictionaries, functions, loops, conditional logic, input/output, game-state validation, randomization, and unit testing.

## 2. Game Components

The game uses 36 Dot tiles:

- Tile values range from `d1` through `d9`.
- Each tile value has four copies.
- A tile is represented as a string, for example `d1`, `d5`, or `d9`.

The remaining wall is represented by the `DOTS` dictionary. When a tile is drawn, its available count is reduced. A tile key is removed when no copies remain.

## 3. Starting a Game

When a new game starts, the program:

1. Initializes the game state and creates the 36-tile wall.
2. Deals four tiles to the computer and four tiles to the human player.
3. Displays the game table, including open tiles, concealed hands (or concealed-tile blocks when debug mode is off), discards, and remaining tiles.
4. Asks `Computer play first? (y/n):`.
5. Starts with the selected player.

Both players begin with four tiles. The player who goes first draws during the first turn.

## 4. Game Instructions

### Drawing tiles

- The active player draws from the remaining wall when required.
- The player's hand and remaining-tile count are updated.

### Discarding tiles

- A player selects a tile from their hand.
- The selected tile is removed from the hand and added to that player's discard pile.
- The most recent discard is displayed separately on the game table.
- A discard is not a draw, so discarding does not reduce the remaining-wall count.

### Re-arranging tiles

- The human player can choose the re-arrange action.
- The submitted arrangement is accepted only when its tile counts match the current hand.
- Re-arranging changes tile order, not tile identity or quantity.

### Claiming a discard

When the opponent has a discard available, a player may choose to draw or claim. The claim logic checks whether the player's tiles and the latest opponent discard form a valid Pung or Chow. A pair claim may also be used to declare a win when the resulting hand satisfies the win check.

### Winning the game

The documented winning combinations are:

1. **Pair + Chow**
   - Pair: two identical tiles.
   - Chow: three consecutive tile values.
   - Example: `d4, d4, d7, d8, d9`.

2. **Pung + Pair**
   - Pung: three identical tiles.
   - Pair: two identical tiles.
   - Example: `d5, d5, d5, d8, d8`.

The program checks a candidate hand using `check_win()` and displays the winner and final game table when a win is detected.

## 5. Computer Player

The computer player performs its turn automatically. Its functions include:

- Drawing a tile from the remaining wall.
- Checking whether the latest human discard can be claimed.
- Checking for a winning hand.
- Evaluating tile availability using the remaining wall counts.
- Selecting a tile to discard.
- Updating its hand, open tiles, and discard pile.

The computer's concealed hand is hidden during normal display. Use `-debug` to display it.

## 6. Winner Verification

When a player wins, the program identifies the winner and displays the final game table. The table shows the players' open tiles, hands according to the display mode, discard piles, and remaining tiles.

## 7. Main Game Flow

After a round ends, the program asks whether to play again:

- `y` — start another round.
- `n` — exit the game.

The help display (`-h`) prints the command syntax and a short explanation of the game rules. The program also provides a built-in automated-test checklist.

## 8. Requirements

- Python 3
- No third-party packages are required. The external tests use Python's standard-library `unittest` framework.

## 9. How to Run the Game

Open a terminal or command prompt, navigate to the project directory, and run:

```bash
python mini_mahjong.py
```

The command-line syntax is:

```text
python mini_mahjong.py [-h] [-debug] [-randomseed <INTEGER>]
```

Arguments:

| Argument                | Meaning                                                                                                                          |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `-h`                    | Display help and a short explanation of the game.                                                                                |
| `-debug`                | Enable debug mode. The computer player's concealed tiles are displayed.                                                          |
| `-randomseed <INTEGER>` | Set the random-number seed to an integer so randomized tile dealing can be reproduced. An integer value must follow this option. |

### Examples

Start the game with the default random behavior:

```bash
python mini_mahjong.py
```

Start the game in debug mode and set the random seed to 20:

```bash
python mini_mahjong.py -debug -randomseed 20
```

Display the help:

```bash
python mini_mahjong.py -h
```

## 10. How to Run the Unit Tests

Place `testcases.py` and `mini_mahjong.py` in the same directory. Run the external unit tests with:

```bash
python testcases.py
```

The test module contains **31 test methods**. It imports `mini_mahjong.py` and tests the game functions without changing the game source.

### Test Coverage

The 31 test methods cover:

- 1. Drawing a requested number of tiles and drawing all remaining tiles.
- 2. Removing exhausted tile keys from the wall.
- 3. Adding a drawn tile to the current player's hand.
- 4. Human discard handling, including valid and invalid discard selections.
- 5. Pair, Pung, and Chow validation.
- 6. Winning-hand patterns and permutations of valid winning hands.
- 7. Invalid hands.
- 8. Four-tile starting hands for both players.
- 9. Accounting for all 36 tiles after the deal.
- 10. Confirming that four publicly discarded `d1` tiles are no longer available in the wall.
- 11. Computer-player claim decisions for Pung and Chow.
- 12. Computer helper functions for tile availability and discard evaluation.
- 13. Printing the built-in test-case checklist.
- 14. Re-prompting after an invalid menu choice.

### Unit Test Results

The recorded execution of `python testcases.py` produced:

```text
Ran 31 tests in 0.004s

OK
```

All 31 test methods passed in that recorded run, with no failures or errors. The detailed output is saved in `testing_results.txt`. Run the tests again after changing either the game source or the test suite to generate results for the latest versions.

## 12. Random Seeds

A random seed makes randomized dealing reproducible for the same code and execution conditions. For repeatable initialization checks, run the game with an integer seed, for example:

```bash
python mini_mahjong.py -randomseed 20
```

A seeded run is useful for reproducing a particular initial deal. It does not by itself exercise every possible game path.

## 13. Testing Scope and Future Testing

The 31 unit tests cover important functions and representative game conditions. They do not prove that every possible full-game path has been exercised. Further testing may expand coverage for:

- More human claim, draw, discard, and rearrangement input sequences.
- Additional computer claim and discard decisions.
- Complete games using additional random seeds.
- Empty-wall and end-of-round behavior.
- Invalid command-line arguments and missing seed values.
- Additional winning and non-winning tile arrangements.

Keep the README and test checklist synchronized whenever test cases are added, removed, or renamed.
