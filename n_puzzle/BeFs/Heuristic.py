from Board import Board
import numpy as np


class Heuristic:

    def Manhattan(self, board):
        heuristic = 0
        board = np.array(board)
        b = Board()
        goal = np.array(b.getBoard())

        for x in range(len(board)):
            for y in range(len(board)):
                if board[y][x] and goal[y][x] != board[y][x]:
                    row, col = np.where(goal == board[y][x])
                    heuristic += abs(row[0] - y) + abs(col[0] - x)
        return heuristic
