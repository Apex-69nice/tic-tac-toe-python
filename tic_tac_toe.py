"""
Simple Tic Tac Toe Game
Player vs Computer
"""

def print_board(board):
    """Display the current board state"""
    print("\n")
    for i in range(3):
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]} ")
        if i < 2:
            print("-----------")
    print("\n")

def is_winner(board, player):
    """Check if the given player has won"""
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False

def is_board_full(board):
    """Check if the board is full"""
    return all(cell != " " for row in board for cell in row)

def get_empty_cells(board):
    """Return list of empty cell coordinates"""
    empty = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                empty.append((i, j))
    return empty

def minimax(board, depth, is_maximizing):
    """Minimax algorithm for AI decision making"""
    if is_winner(board, "O"):
        return 10 - depth
    if is_winner(board, "X"):
        return depth - 10
    if is_board_full(board):
        return 0
    
    if is_maximizing:
        best_score = float("-inf")
        for row, col in get_empty_cells(board):
            board[row][col] = "O"
            score = minimax(board, depth + 1, False)
            board[row][col] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for row, col in get_empty_cells(board):
            board[row][col] = "X"
            score = minimax(board, depth + 1, True)
            board[row][col] = " "
            best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    """Find the best move for the AI using minimax"""
    best_score = float("-inf")
    best_move = None
    
    for row, col in get_empty_cells(board):
        board[row][col] = "O"
        score = minimax(board, 0, False)
        board[row][col] = " "
        
        if score > best_score:
            best_score = score
            best_move = (row, col)
    
    return best_move

def play_game():
    """Main game loop"""
    board = [[" " for _ in range(3)] for _ in range(3)]
    
    print("=" * 20)
    print("  TIC TAC TOE")
    print("=" * 20)
    print("You are X, Computer is O")
    print("Enter your move as: row col (0-2 for each)")
    
    while True:
        print_board(board)
        
        # Player move
        while True:
            try:
                move = input("Your move (row col): ").strip().split()
                row, col = int(move[0]), int(move[1])
                
                if row < 0 or row > 2 or col < 0 or col > 2:
                    print("Invalid move! Use numbers 0-2.")
                    continue
                if board[row][col] != " ":
                    print("Cell already taken!")
                    continue
                
                board[row][col] = "X"
                break
            except (ValueError, IndexError):
                print("Invalid input! Use format: row col (e.g., 0 1)")
        
        # Check if player won
        if is_winner(board, "X"):
            print_board(board)
            print("🎉 You win!")
            break
        
        # Check if board is full
        if is_board_full(board):
            print_board(board)
            print("🤝 It's a tie!")
            break
        
        # Computer move
        print("Computer is thinking...")
        move = get_best_move(board)
        if move:
            board[move[0]][move[1]] = "O"
        
        # Check if computer won
        if is_winner(board, "O"):
            print_board(board)
            print("💻 Computer wins!")
            break
        
        # Check if board is full
        if is_board_full(board):
            print_board(board)
            print("🤝 It's a tie!")
            break

if __name__ == "__main__":
    play_game()
    
    while input("\nPlay again? (yes/no): ").strip().lower() == "yes":
        play_game()
    
    print("Thanks for playing!")