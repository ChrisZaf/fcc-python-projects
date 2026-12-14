def hanoi_solver(number):
    rod1 = list(range(number, 0, -1))
    rod2 = []
    rod3 = []
    moves = [f"{rod1} {rod2} {rod3}"]

    def solve(discs, start, assistance, finish):
        if discs == 0:
            return
        solve(discs - 1, start, finish, assistance)
        finish.append(start.pop())
        moves.append(f"{rod1} {rod2} {rod3}")
        solve(discs - 1, assistance, start, finish)

    solve(number, rod1, rod2, rod3)
    return "\n".join(moves)

    solve(number, rod1, rod2, rod3)
    return "\n".join(moves)
