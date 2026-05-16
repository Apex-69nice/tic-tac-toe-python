# Python Tic Tac Toe Game

A simple, interactive Tic Tac Toe game where you play against an unbeatable AI opponent!

## Features

✅ **Player vs Computer** - Challenge an AI that uses the minimax algorithm
✅ **Interactive CLI** - Easy-to-use command-line interface
✅ **Win/Loss/Tie Detection** - Game automatically detects game states
✅ **Unbeatable AI** - The computer plays optimally
✅ **Replay Option** - Play multiple games in a session

## Requirements

- Python 3.6+
- No external dependencies

## How to Run

```bash
python tic_tac_toe.py
```

## How to Play

1. Run the game script
2. Enter your move as two numbers: `row col` (both 0-2)
3. You are **X** and the computer is **O**
4. The board positions are:
   ```
   0,0 | 0,1 | 0,2
   -----------
   1,0 | 1,1 | 1,2
   -----------
   2,0 | 2,1 | 2,2
   ```

### Example Moves

- `0 0` - Top left corner
- `1 1` - Center
- `2 2` - Bottom right corner

## Game Rules

- Players take turns placing marks on a 3x3 grid
- First player to get 3 in a row (horizontally, vertically, or diagonally) wins
- If the board fills up with no winner, the game is a tie
- The computer always plays optimally

## AI Algorithm

The game uses the **Minimax algorithm** to ensure the computer plays perfectly. The AI evaluates all possible game states and chooses the move that maximizes its chances of winning.

## License

MIT

Enjoy the game! 🎮