from typing import List

Board = List[List[int]]

# globalny licznik prób
attempts = 0


def is_valid(board: Board, row: int, col: int, num: int, n: int) -> bool:
    """Sprawdza, czy num może zostać wstawione w board[row][col]."""
    size = n * n

    # sprawdź wiersz
    if num in board[row]:
        return False

    # sprawdź kolumnę
    for r in range(size):
        if board[r][col] == num:
            return False

    # sprawdź blok n x n
    start_row, start_col = (row // n) * n, (col // n) * n
    for i in range(n):
        for j in range(n):
            if board[start_row + i][start_col + j] == num:
                return False

    return True


def solve_sudoku(board: Board, n: int) -> bool:
    """Rozwiązuje Sudoku n^2 x n^2 metodą backtracking."""
    global attempts
    size = n * n

    for row in range(size):
        for col in range(size):
            if board[row][col] == 0:  # puste pole
                for num in range(1, size + 1):
                    attempts += 1  # każda próba wstawienia liczby to 1 krok
                    if is_valid(board, row, col, num, n):
                        board[row][col] = num
                        if solve_sudoku(board, n):
                            return True
                        board[row][col] = 0  # backtrack
                return False
    return True


def is_valid_sudoku(board: Board, n: int) -> bool:
    """Walidator Sudoku n^2 x n^2."""
    size = n * n

    # sprawdzanie wierszy
    for row in board:
        nums = [x for x in row if x != 0]
        if len(nums) != len(set(nums)):
            return False

    # sprawdzanie kolumn
    for col in range(size):
        nums = [board[row][col] for row in range(size) if board[row][col] != 0]
        if len(nums) != len(set(nums)):
            return False

    # sprawdzanie bloków n x n
    for box_row in range(0, size, n):
        for box_col in range(0, size, n):
            nums = []
            for i in range(n):
                for j in range(n):
                    val = board[box_row + i][box_col + j]
                    if val != 0:
                        nums.append(val)
            if len(nums) != len(set(nums)):
                return False

    return True


def print_board(board: Board):
    """Ładne drukowanie planszy Sudoku."""
    for row in board:
        print(" ".join(str(x) if x != 0 else "." for x in row))
    print()



if __name__ == "__main__":
    n = int(input("Podaj rozmiar pod-kwadratu n (np. 3 dla 9x9 Sudoku): "))
    size = n * n

    print(f"Podaj planszę Sudoku {size}x{size}, użyj 0 dla pustych pól:")

    board = []
    for i in range(size):
        row = list(map(int, input().split()))
        if len(row) != size:
            raise ValueError("Niepoprawna liczba kolumn w wierszu!")
        board.append(row)

    print("\nPlansza początkowa:")
    print_board(board)

    if not is_valid_sudoku(board, n):
        print("BŁĄD: Plansza jest niepoprawna!")
    else:
        print("Plansza poprawna, próbuję rozwiązać...\n")
        if solve_sudoku(board, n):
            print("Rozwiązane Sudoku:")
            print_board(board)
        else:
            print("Brak rozwiązania dla tej planszy.")
