#!/usr/bin/env python3
"""Minesweeper board generator with solver hints."""
import sys, random
def generate(w=10, h=10, mines=15, seed=42):
    random.seed(seed)
    board = [[0]*w for _ in range(h)]
    positions = random.sample([(r,c) for r in range(h) for c in range(w)], mines)
    for r, c in positions: board[r][c] = -1
    for r in range(h):
        for c in range(w):
            if board[r][c] == -1: continue
            board[r][c] = sum(1 for dr in (-1,0,1) for dc in (-1,0,1)
                             if 0<=r+dr<h and 0<=c+dc<w and board[r+dr][c+dc]==-1)
    return board
def render(board, reveal=True):
    syms = {-1: '💣', 0: '·'}
    for row in board:
        print("  " + " ".join(syms.get(c, str(c)) for c in row) if reveal else "  " + "■ " * len(row))
if __name__ == "__main__":
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    h = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    m = int(sys.argv[3]) if len(sys.argv) > 3 else 15
    board = generate(w, h, m)
    render(board)
    print(f"\n{w}×{h} board, {m} mines")
