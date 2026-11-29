# Traditional Mahjong Game

## 1. Project Overview

Traditional Mahjong Game is a two-player, Python-based mini Mahjong game that uses only Dot tiles. One player is controlled by the user (Human), and the other player is controlled by the computer (Computer).

- **Human player:** chooses whether to draw or claim an available discard, and chooses whether to discard, rearrange, or declare a win.
- **Computer player:** automatically draws, checks for winning hands and eligible claims, evaluates tile availability, and selects tiles to discard.

This project demonstrates Python programming concepts including variables, lists, dictionaries, functions, loops, conditional statements, input/output, randomization, and unit testing.

> This is a simplified, five-tile Mahjong-style game for the course project. It is not a complete implementation of all traditional Mahjong rules.

## 2. Game Components

The game uses **“Dot”** tiles only, with **36 tiles**:

- Tile values range from `d1` through `d9`.
- There are four copies of each tile value.
- A tile is represented by a string, such as `d1`, `d5`, or `d9`.

The remaining tiles are stored in the `DOTS` dictionary. When a tile is drawn, its available count is reduced. When all copies of a tile have been drawn, that tile key is removed from the dictionary.

The game state also keeps track of:

- Each player's hand (`play_tile`).
- Each player's exposed/open tiles (`open_tile`).
- Each player's discard pile (`discard_tile`).
- The current player (`current_player`).
- The number of tiles remaining in the wall (`remain_tiles`).

## 3. Starting a Game

When a new round starts, the program:

1. Initializes the game state and creates the 36-tile Dot wall.
2. Deals four tiles to the Computer and four tiles to the Human.
3. Sets the Computer as the default starting player.
4. Asks the user: `Computer play first? (y/n):`.
5. Uses the selected player to begin the round.

Both players start with four tiles. The player who goes first draws during the first turn. The active player then follows the game's draw/claim, win-check, and discard logic.

## 4. How to Play

### 4.1 Choose the starting player

At the beginning of each round, answer the prompt:

- `y` — Computer plays first.
- `n` — Human plays first.

### 4.2 Draw a tile

A player draws one tile from the remaining wall when the turn logic requires a draw. The drawn tile is added to that player's hand, and the remaining-wall count is reduced by one.

When an opponent has a discard available, the Human player is prompted to choose whether to claim it or draw.

### 4.3 Discard a tile

The Human player can choose the discard action and enter one tile from the current hand, for example `d5`.

- The selected tile must be in the player's hand.
- The discarded tile is removed from the hand and added to that player's discard pile.
- The most recent discard is displayed separately.
- Discarding does not reduce the remaining-wall count.

The Computer selects a tile to discard automatically.

### 4.4 Rearrange tiles

The Human player can choose the rearrange action and enter the desired order of the tiles.

The rearranged hand is accepted only when its tile counts match the current hand. Rearranging changes the order of the tiles, not the tile identities or quantities.

### 4.5 Claim an opponent's discard

When an opponent has a discard available, the player may have an opportunity to claim it.

The supported claim operations are:

- **Pair claim to win:** claim the opponent's discarded tile when it completes a winning hand.
- **Pung:** use two matching tiles from the player's hand together with the opponent's matching discard to make three identical tiles.
- **Chow:** use two tiles from the player's hand together with the opponent's discard to make three consecutive tile values.

The Human player makes the claim/draw choice through the prompts. The Computer checks possible claims automatically.

## 5. Winning Conditions

A winning hand contains exactly **five tiles** and must match one of the following combinations:

### 5.1 Pair + Chow

- **Pair:** two identical tiles.
- **Chow:** three consecutive tile values.

Example:

```text
d4, d5, d6, d4, d4
```

This hand contains a Chow (`d4, d5, d6`) and a Pair (`d4, d4`).

Another valid example:

```text
d4, d4, d7, d8, d9
```

### 5.2 Pung + Pair

- **Pung:** three identical tiles.
- **Pair:** two identical tiles of another value.

Example:

```text
d6, d6, d2, d2, d2
```

This hand contains a Pair (`d6, d6`) and a Pung (`d2, d2, d2`).

The `check_win()` function checks whether the supplied five tiles form an approved winning combination. The order of the tiles does not determine whether the combination wins.

## 6. Computer Player

The Computer plays automatically. Its turn logic includes:

1. Checking whether the latest Human discard completes a winning hand.
2. Checking whether it can claim a discard to form a Pung or Chow.
3. Drawing a tile when it does not make a claim.
4. Checking whether its hand is a winning hand.
5. Evaluating tile availability in the remaining wall.
6. Selecting a tile to discard.

The Computer uses the remaining tile counts when evaluating possible discards. When multiple discard choices have the same minimum evaluation, the program may use a random choice to select among them.

### Computer hand display

In normal mode, the Computer's concealed hand is hidden in the game-table display. Use `-debug` to show the Computer's concealed tiles while playing. The Human hand is displayed.

## 7. Game Display and Winner Verification

The game table displays the Computer and Human sections, their open tiles, discard piles, and the number of tiles remaining in the wall.

When a player wins, the program displays the final game table and identifies the winner as `Human WIN!!!` or `Computer WIN!!!`.

The Computer's concealed tiles are visible when debug mode is enabled. In normal mode, its concealed hand remains hidden according to the game's display behavior.

## 8. Main Game Flow

The main program flow is:

1. Read the command-line options.
2. Start a round and initialize the 36-tile wall.
3. Deal four tiles to each player.
4. Ask which player goes first.
5. Continue taking turns while tiles remain:
   - Process the active player's claim/draw decision.
   - Check for a winning hand.
   - If there is no win, process the player's discard decision as applicable.
   - Display the game table.
   - Switch to the other player.
6. If the wall is exhausted without a winner, display the even-game warning.
7. Ask `Play Again (Y/N)?`.
   - `y` — start another round.
   - `n` — exit the game.

## 9. Requirements

- Python 3.
- No third-party packages are required by the game.
- The test suite uses Python's standard-library `unittest` framework.

## 10. How to Run the Game

Open a terminal, navigate to the directory containing `mini_mahjong.py`, and run:

```bash
python mini_mahjong.py
```

### Command-line syntax

```text
python mini_mahjong.py [-h] [-debug] [-randomseed <INTEGER>]
```

| Option | Description |
| --- | --- |
| `-h` | Display the help text and a short explanation of the game. |
| `-debug` | Enable debug mode so the Computer's concealed tiles are displayed. |
| `-randomseed <INTEGER>` | Set the random-number seed. An integer must follow this option. |

### Command examples

Start the game with the default random behavior:

```bash
python mini_mahjong.py
```

Start the game in debug mode:

```bash
python mini_mahjong.py -debug
```

Start the game using seed `20`:

```bash
python mini_mahjong.py -randomseed 20
```

Use debug mode and seed `20` together:

```bash
python mini_mahjong.py -debug -randomseed 20
```

Display the help:

```bash
python mini_mahjong.py -h
```

## 11. Why Use a Random Seed?

The game imports Python's `random` module and uses random choices when selecting tiles. The Computer may also use a random choice when more than one discard has the same minimum evaluation.

A **random seed** initializes Python's pseudo-random number generator. The seed makes the sequence of random choices repeatable when the following are kept the same:

- The seed value.
- The program code and Python behavior.
- The sequence of game actions and random calls.

For example:

```bash
python mini_mahjong.py -randomseed 20
```

Using the same seed again under the same conditions allows a developer or tester to reproduce the same random sequence. This is useful for:

- **Repeatable testing:** run a test scenario again with the same random sequence.
- **Debugging:** reproduce a game setup or computer decision when investigating a problem.
- **Comparing behavior:** compare changes to the program under consistent random conditions.

A seed does **not** mean every game will have the same result regardless of what happens during play. Different player choices or a different sequence of random calls can lead to different later outcomes. Without `-randomseed`, the program uses Python's default random initialization.

## 12. How to Run the Unit Tests

Place `testcases.py` in the same directory as `mini_mahjong.py`.

Run the test suite:

```bash
python testcases.py
```

The project test suite contains **31 unit-test methods**. The tests import the game module and exercise its functions.

### Unit-test coverage

The 31 test methods cover the following areas:

1. Drawing a requested number of tiles.
2. Drawing all remaining tiles.
3. Removing an exhausted tile key from the wall.
4. Adding a drawn tile to the current player's hand.
5. Human discard handling.
6. User tile-list handling.
7. Valid discard selection.
8. Invalid discard selection.
9. Pair validation.
10. Pung validation.
11. Chow validation.
12. Tile-list ordering.
13. Accepting a valid Pung claim.
14. Accepting a valid Chow claim.
15. Rejecting an invalid claim.
16. The approved winning patterns.
17. Permutations of a Chow + Pair winning hand.
18. Permutations of a Pung + Pair winning hand.
19. Rejecting an invalid hand.
20. Human starting hand size.
21. Computer starting hand size.
22. Accounting for all 36 tiles after the deal.
23. Confirming that four publicly discarded `d1` tiles are unavailable in the wall.
24. Returning all tied minimum-value keys.
25. Probability for an available tile.
26. Probability for an unavailable tile.
27. Computer Pung-claim decision.
28. Computer Chow-claim decision.
29. Computer returning no claim when no claim is available.
30. Printing the built-in test-case checklist.
31. Re-prompting after an invalid menu choice.

## 13. Latest Testing Results

The following results are the latest results reported for this project.

### Unit and integration tests

- **31 unit tests:** Passed.
- **Integration tests #1, #2, #3, #8, and #9:** Passed.

### Manual gameplay and presentation checks

| # | Test item | Result |
| --- | --- | --- |
| 1 | Run all 31 unit tests and the listed integration tests | Passed |
| 2 | Verify both Human and Computer gameplay | Passed |
| 3 | Test draw, discard, pair, Chow, and Pung decisions | Passed |
| 4 | Verify that all approved winning combinations are detected correctly | Passed |
| 5 | Confirm that the winning display shows both players' final tiles | Passed |
| 6 | Check that the original game presentation remains unchanged | Passed |
| 7 | Verify that the README and GitHub repository are ready for submission | Passed / checked in |

The results above reflect the testing checklist supplied for this project. Run the tests again against the exact files being submitted if the source code or test suite changes.

## 14. Project Files

The project submission should include:

```text
project-folder/
|
|-- mini_mahjong.py
|-- testcases.py
|-- README.md
```

Add any additional course-submission materials required by the project, such as a demonstration video, if applicable.

## 15. Final Submission Checklist

- [x] Game source code checked in to GitHub.
- [x] 31 unit tests reported as passed.
- [x] Integration tests #1, #2, #3, #8, and #9 reported as passed.
- [x] Human and Computer gameplay checked.
- [x] Draw, discard, pair, Chow, and Pung decisions checked.
- [x] Winning combinations checked.
- [x] Winning display and original presentation checked.
- [x] README updated to describe the current implementation and command-line options.

---

**Project:** Traditional Mahjong Game  
**Main program:** `mini_mahjong.py`  
**Test module:** `testcases.py`
