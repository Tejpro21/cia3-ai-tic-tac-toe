"""AI Tic-Tac-Toe: human X vs optimal Minimax AI O."""
from math import inf

WIN_LINES = ((0,1,2), (3,4,5), (6,7,8),
             (0,3,6), (1,4,7), (2,5,8),
             (0,4,8), (2,4,6))

def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None

def minimax(board, maximizing, alpha=-inf, beta=inf, depth=0):
    result = winner(board)
    if result == "O":
        return 10 - depth, None
    if result == "X":
        return depth - 10, None
    if " " not in board:
        return 0, None

    best_move = None
    if maximizing:
        best_score = -inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score, _ = minimax(board, False, alpha, beta, depth + 1)
                board[i] = " "
                if score > best_score:
                    best_score, best_move = score, i
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score, best_move
    else:
        best_score = inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score, _ = minimax(board, True, alpha, beta, depth + 1)
                board[i] = " "
                if score < best_score:
                    best_score, best_move = score, i
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
        return best_score, best_move

def display(board):
    cells = [board[i] if board[i] != " " else str(i + 1) for i in range(9)]
    print(f"\n {cells[0]} | {cells[1]} | {cells[2]}")
    print("---+---+---")
    print(f" {cells[3]} | {cells[4]} | {cells[5]}")
    print("---+---+---")
    print(f" {cells[6]} | {cells[7]} | {cells[8]}\n")

def play():
    board = [" "] * 9
    print("=== AI TIC-TAC-TOE ===\nYou are X. The AI is O.")
    while True:
        display(board)
        try:
            move = int(input("Choose a cell (1-9): ")) - 1
            if move not in range(9) or board[move] != " ":
                print("That cell is unavailable. Try again.")
                continue
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        board[move] = "X"
        if winner(board):
            display(board)
            print("You win!")
            break
        if " " not in board:
            display(board)
            print("It's a draw!")
            break

        _, ai_move = minimax(board, True)
        board[ai_move] = "O"
        print(f"AI chooses cell {ai_move + 1}.")
        if winner(board):
            display(board)
            print("AI wins. Better luck next time!")
            break
        if " " not in board:
            display(board)
            print("It's a draw!")
            break

if __name__ == "__main__":
    play()
