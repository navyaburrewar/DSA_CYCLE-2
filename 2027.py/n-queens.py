
"""
The main idea is:
Randomly place all queens → Find conflicts → Select a conflicted queen → Find the minimum-conflict position → Move the queen → Repeat until a solution is found.

"""


import random

def min_conflicts(n):

    # Random initial placement of queens
    board = [random.randint(0, n - 1) for _ in range(n)]

    while True:

        conflicted = []

        # Find queens that have conflicts
        for row in range(n):
            count = 0
    
            for i in range(n):
                if i != row:
                    if (board[i] == board[row] or
                        abs(board[i] - board[row]) == abs(i - row)):
                        count += 1

            if count > 0:
                conflicted.append(row)

        # Check whether a solution is found
        if not conflicted:
            print("Solution:", board)

            # Display the chessboard
            for row in range(n):
                for col in range(n):
                    if board[row] == col:
                        print("Q", end=" ")
                    else:
                        print(".", end=" ")
                print()

            return

        # Select a random conflicted queen
        row = random.choice(conflicted)

        min_conflict = float('inf')
        best_cols = []

        # Find the column with minimum conflicts
        for col in range(n):

            count = 0

            for i in range(n):
                if i != row:
                    if (board[i] == col or
                        abs(board[i] - col) == abs(i - row)):
                        count += 1

            if count < min_conflict:
                min_conflict = count
                best_cols = [col]

            elif count == min_conflict:
                best_cols.append(col)

        # Move the queen to a minimum-conflict column
        board[row] = random.choice(best_cols)


# Main program
n = int(input("Enter N: "))

if n == 1 or n >= 4:
    min_conflicts(n)

elif n == 2 or n == 3:
    print("No solution exists!")

else:
    print("Enter a positive number!")