import numpy as np

def initialize_board():
    return np.zeros((9, 9), dtype=int)

def input_board():
    board = []
    for i in range(9):
        row = list(map(int, input(f"Enter row {i+1} (space-separated, use 0 for empty): ").split()))
        if len(row) != 9:
            print("Each row must contain exactly 9 numbers.")
            return input_board()
        board.append(row)
    return np.array(board)

def display_board(board):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print()

def is_valid(board, row, col, num):
    # Check row
    if num in board[row]:
        return False
    # Check column
    if num in board[:, col]:
        return False
    # Check 3x3 box
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    subgrid = board[start_row:start_row+3, start_col:start_col+3]
    if num in subgrid:
        return False
    return True

def solve_sudoku(board):
    for row in range(9):
        for col in range(9):
            if board[row, col] == 0:  # Empty cell
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row, col] = num
                        if solve_sudoku(board):
                            return True
                        board[row, col] = 0  # Backtrack
                return False  # No valid number found
    return True

def main():
    print("Input your Sudoku puzzle:")
    board = input_board()
    print("\nSolving...\n")
    if solve_sudoku(board):
        print("Solved Sudoku:")
        display_board(board)
    else:
        print("No solution exists.")

if __name__ == "__main__":
    main()
