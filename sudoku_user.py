from typing import List

Board = List[List[int]]

user_moves = 0
user_errors = 0


def is_valid(board: Board, row: int, col: int, num: int, n: int) -> bool:
    size = n * n

    if num in board[row]:
        return False

    for r in range(size):
        if board[r][col] == num:
            return False

    start_row, start_col = (row // n) * n, (col // n) * n
    for i in range(n):
        for j in range(n):
            if board[start_row + i][start_col + j] == num:
                return False

    return True


def solve_sudoku(board: Board, n: int) -> bool:
    size = n * n

    for row in range(size):
        for col in range(size):
            if board[row][col] == 0:
                for num in range(1, size + 1):
                    if is_valid(board, row, col, num, n):
                        board[row][col] = num
                        if solve_sudoku(board, n):
                            return True
                        board[row][col] = 0
                return False
    return True


def is_valid_sudoku(board: Board, n: int) -> bool:
    size = n * n

    for row in board:
        nums = [x for x in row if x != 0]
        if len(nums) != len(set(nums)):
            return False

    for col in range(size):
        nums = [board[row][col] for row in range(size) if board[row][col] != 0]
        if len(nums) != len(set(nums)):
            return False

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
    for row in board:
        print(" ".join(str(x) if x != 0 else "." for x in row))
    print()


def user_play(board: Board, n: int, max_errors: int = 3):
    global user_moves, user_errors
    size = n * n

    while True:
        print_board(board)

        # sprawdź czy już rozwiązane
        if all(all(cell != 0 for cell in row) for row in board):
            print("🎉 Gratulacje, rozwiązałeś Sudoku samodzielnie!")
            break

        cmd = input("Podaj ruch (wiersz kolumna liczba) lub 'solve' aby komputer dokończył: ")

        if cmd.strip().lower() == "solve":
            if solve_sudoku(board, n):
                print(" Komputer rozwiązał Sudoku:")
                print_board(board)
            else:
                print(" Brak rozwiązania.")
            break

        try:
            row, col, num = map(int, cmd.split())
        except ValueError:
            print(" Błędny format. Użyj: wiersz kolumna liczba (np. '1 3 5').")
            continue

        if not (1 <= row <= size and 1 <= col <= size and 1 <= num <= size):
            print(" Wartości poza zakresem.")
            continue

        if board[row - 1][col - 1] != 0:
            print(" To pole jest już zajęte.")
            continue

        if is_valid(board, row - 1, col - 1, num, n):
            board[row - 1][col - 1] = num
            user_moves += 1
            print(f" Ruch zaakceptowany (liczba ruchów: {user_moves}).")
        else:
            user_errors += 1
            print(f" Ten ruch jest niepoprawny! Błędy: {user_errors}/{max_errors}")
            if user_errors >= max_errors:
                print(" Przekroczono limit błędów. Koniec gry.")
                break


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
        print("Plansza poprawna, możesz grać!")
        user_play(board, n, max_errors=3)
