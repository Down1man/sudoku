from typing import List  # import aliasu List z modułu typing, używany do adnotacji typów

Board = List[List[int]]  # alias typu: plansza to lista wierszy, każdy wiersz to lista intów

# globalny licznik prób
attempts = 0  # zmienna globalna zliczająca próby wstawienia liczby (metryka)

def is_valid(board: Board, row: int, col: int, num: int, n: int) -> bool:  # definiuje funkcję sprawdzającą legalność wstawienia num
    """Sprawdza, czy num może zostać wstawione w board[row][col]."""  # dokumentacja funkcji (krótki opis)
    size = n * n  # oblicza wielkość całej planszy (n^2, np. n=3 -> size=9)

    # sprawdź wiersz
    if num in board[row]:  # jeśli num już występuje w danym wierszu -> nie jest legalne
        return False  # zwróć False, bo konflikt w wierszu

    # sprawdź kolumnę
    for r in range(size):  # iteruje wszystkie wiersze, aby sprawdzić wartość w tej kolumnie
        if board[r][col] == num:  # jeśli w kolumnie istnieje już num
            return False  # konflikt w kolumnie -> nielegalne

    # sprawdź blok n x n
    start_row, start_col = (row // n) * n, (col // n) * n  # oblicza współrzędne lewego-górnego rogu bloku, do którego należy komórka
    for i in range(n):  # iteruje po wierszach wewnątrz bloku
        for j in range(n):  # iteruje po kolumnach wewnątrz bloku
            if board[start_row + i][start_col + j] == num:  # jeśli w bloku znajdzie się ten sam num
                return False  # konflikt w bloku -> nielegalne

    return True  # brak konfliktów we wszystkich trzech sprawdzeniach -> wstawienie jest legalne


def solve_sudoku(board: Board, n: int) -> bool:  # główna funkcja rozwiązująca sudoku metodą backtrackingu
    """Rozwiązuje Sudoku n^2 x n^2 metodą backtracking."""  # docstring funkcji
    global attempts  # deklaruje, że będziemy używać globalnej zmiennej attempts do zliczania prób
    size = n * n  # rozmiar planszy (liczba wierszy/kolumn)

    for row in range(size):  # iteruj przez wszystkie wiersze od 0 do size-1
        for col in range(size):  # dla każdego wiersza iteruj przez wszystkie kolumny
            if board[row][col] == 0:  # jeśli obecne pole jest puste (oznaczone 0)
                for num in range(1, size + 1):  # próbuj wstawić każdą liczbę od 1 do size
                    attempts += 1  # każda próba wstawienia liczby zwiększa licznik prób
                    if is_valid(board, row, col, num, n):  # jeśli wstawienie num jest legalne
                        board[row][col] = num  # tymczasowo wstaw num do planszy
                        if solve_sudoku(board, n):  # rekurencyjnie spróbuj rozwiązać dalszą część planszy
                            return True  # jeśli rekurencja znajdzie rozwiązanie, zwróć True (przekaż sukces wyżej)
                        board[row][col] = 0  # jeśli rekurencja nie znalazła rozwiązania -> cofnij wstawienie (backtrack)
                return False  # jeśli żadna liczba nie pasuje w tym pustym polu -> brak rozwiązania na tej ścieżce
    return True  # jeśli nie znaleziono żadnego pustego pola -> cała plansza jest wypełniona i poprawna -> sukces


def is_valid_sudoku(board: Board, n: int) -> bool:  # walidator początkowej planszy (czy nie ma konfliktów)
    """Walidator Sudoku n^2 x n^2."""  # docstring funkcji walidującej
    size = n * n  # rozmiar planszy

    # sprawdzanie wierszy
    for row in board:  # iteruj każdy wiersz planszy
        nums = [x for x in row if x != 0]  # zbierz tylko niezerowe wartości (pomiń puste pola)
        if len(nums) != len(set(nums)):  # jeśli lista ma duplikaty, długość listy != długość zbioru
            return False  # powtarzające się liczby w wierszu -> plansza niepoprawna

    # sprawdzanie kolumn
    for col in range(size):  # dla każdej kolumny po indeksie
        nums = [board[row][col] for row in range(size) if board[row][col] != 0]  # zbierz niezerowe wartości tej kolumny
        if len(nums) != len(set(nums)):  # jeśli są duplikaty w kolumnie
            return False  # plansza niepoprawna

    # sprawdzanie bloków n x n
    for box_row in range(0, size, n):  # iteruj przez początkowe wiersze każdego bloku (co n)
        for box_col in range(0, size, n):  # iteruj przez początkowe kolumny każdego bloku (co n)
            nums = []  # lista wartości z bieżącego bloku
            for i in range(n):  # iteruj po wierszach wewnątrz bloku
                for j in range(n):  # iteruj po kolumnach wewnątrz bloku
                    val = board[box_row + i][box_col + j]  # odczytaj wartość komórki w bloku
                    if val != 0:  # jeśli pole nie jest puste
                        nums.append(val)  # dodaj wartość do listy
            if len(nums) != len(set(nums)):  # jeśli w bloku występują duplikaty
                return False  # plansza niepoprawna

    return True  # jeśli wszystkie sprawdzenia przeszły -> plansza początkowa jest poprawna


def print_board(board: Board):  # funkcja pomocnicza do ładnego wyświetlania planszy
    """Ładne drukowanie planszy Sudoku."""  # docstring funkcji drukującej
    for row in board:  # dla każdego wiersza w planszy
        print(" ".join(str(x) if x != 0 else "." for x in row))  # drukuj wartości oddzielone spacją, 0 jako '.'
    print()  # wydrukuj pusty wiersz dla odstępu po planszy



if __name__ == "__main__":  # blok uruchamiany tylko gdy plik jest wykonywany bezpośrednio
    n = int(input("Podaj rozmiar pod-kwadratu n (np. 3 dla 9x9 Sudoku): "))  # wczytaj n (rozmiar pod-bloku) i zamień na int
    size = n * n  # oblicz rozmiar całej planszy (n^2)

    print(f"Podaj planszę Sudoku {size}x{size}, użyj 0 dla pustych pól:")  # instrukcja dla użytkownika

    board = []  # inicjalizuj pustą listę, do której dodasz wiersze planszy
    for i in range(size):  # powtarzaj dla każdego wiersza (użytkownik wpisze size wierszy)
        row = list(map(int, input().split()))  # wczytaj linię, podziel na liczby i skonwertuj każdą na int
        if len(row) != size:  # jeśli wiersz ma niepoprawną liczbę kolumn
            raise ValueError("Niepoprawna liczba kolumn w wierszu!")  # zgłoś błąd i przerwij
        board.append(row)  # dodaj poprawny wiersz do planszy

    print("\nPlansza początkowa:")  # informacja przed wydrukiem wczytanej planszy
    print_board(board)  # wywołaj funkcję drukującą planszę

    if not is_valid_sudoku(board, n):  # sprawdź czy wczytana plansza jest poprawna (bez konfliktów)
        print("BŁĄD: Plansza jest niepoprawna!")  # jeśli nie -> poinformuj użytkownika
    else:
        print("Plansza poprawna, próbuję rozwiązać...\n")  # jeśli ok -> komunikat o starcie rozwiązywania
        if solve_sudoku(board, n):  # uruchom solver; jeśli zwróci True
            print("Rozwiązane Sudoku:")  # komunikat o sukcesie
            print_board(board)  # wydrukuj rozwiązanie
        else:
            print("Brak rozwiązania dla tej planszy.")  # jeśli solver nie znalazł rozwiązania -> komunikat
