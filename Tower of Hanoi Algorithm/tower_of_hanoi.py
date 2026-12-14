def hanoi_solver(number):
    # 1. Set up the three rods (rod1 starts with all discs, largest at index 0)
    rod1 = list(range(number, 0, -1))
    rod2 = []
    rod3 = []

    # 2. Save the starting layout before making any moves
    moves = [f"{rod1} {rod2} {rod3}"]

    # 3. Recursive helper that moves 'discs' from 'start' to 'finish'
    def solve(discs, start, assistance, finish):
        # Base case: stop when there are no discs left to move
        if discs == 0:
            return

        # Step A: Move the smaller stack on top out of the way onto 'assistance'
        solve(discs - 1, start, finish, assistance)

        # Step B: Move the bottom disc to 'finish' and record the new rod states
        finish.append(start.pop())
        moves.append(f"{rod1} {rod2} {rod3}")

        # Step C: Move the smaller stack from 'assistance' onto 'finish'
        solve(discs - 1, assistance, start, finish)

    # 4. Start the recursion and join every recorded line into one string
    solve(number, rod1, rod2, rod3)
    return "\n".join(moves)