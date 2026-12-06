"""Checks whether a tic-tac-toe bot can ever lose.

The human (X) plays EVERY possible sequence of moves; the bot (O) answers with
its own logic each time. If the human can win in even one line, the bot is
beatable and the first losing line is printed.

Usage (run it in the folder that contains your main.py):
    python check_bot.py main hard_bot
    python check_bot.py main hard_bot 30      # 30 random seeds (default 15)

The bot function gets the table (3x3 list of "X", "O", " ") and must return
either a string like "2-3" (row-column, 1-based) or a tuple (row, column), 0-based.
The bot always plays "O". It is checked both when the human starts and when
the bot starts.
"""
import contextlib
import copy
import importlib
import io
import random
import sys

LINES = [
    [(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)],
]


def winner(table):
    for line in LINES:
        marks = {table[r][c] for r, c in line}
        if len(marks) == 1 and marks != {" "}:
            return marks.pop()
    return None


def to_cell(bot_answer):
    if isinstance(bot_answer, str):
        row, column = bot_answer.strip().split("-")
        return int(row) - 1, int(column) - 1
    return bot_answer


def explore(bot, bot_first):
    result = {"games": 0, "lost": None, "invalid": None}

    def play(table, turn, history):
        if result["lost"] or result["invalid"]:
            return
        who = winner(table)
        if who == "X":
            result["games"] += 1
            result["lost"] = history
            return
        if who == "O" or all(cell != " " for row in table for cell in row):
            result["games"] += 1
            return
        if turn == "X":
            for r in range(3):
                for c in range(3):
                    if table[r][c] == " ":
                        table[r][c] = "X"
                        play(table, "O", history + ["X%d-%d" % (r + 1, c + 1)])
                        table[r][c] = " "
            return
        with contextlib.redirect_stdout(io.StringIO()):
            answer = bot(copy.deepcopy(table), "O", "X")
        try:
            r, c = to_cell(answer)
            ok = table[r][c] == " "
        except Exception:
            ok = False
        if not ok:
            result["invalid"] = history + ["bot answered %r" % (answer,)]
            return
        table[r][c] = "O"
        play(table, "X", history + ["O%d-%d" % (r + 1, c + 1)])
        table[r][c] = " "

    play([[" "] * 3 for _ in range(3)], "O" if bot_first else "X", [])
    return result


def main():
    module_name = sys.argv[1] if len(sys.argv) > 1 else "main"
    function_name = sys.argv[2] if len(sys.argv) > 2 else "hard_bot"
    seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    bot = getattr(importlib.import_module(module_name), function_name)

    all_ok = True
    for bot_first in (False, True):
        label = "bot moves first " if bot_first else "human moves first"
        games = 0
        problem = None
        for seed in range(seeds):
            random.seed(seed)
            res = explore(bot, bot_first)
            games += res["games"]
            problem = res["lost"] or res["invalid"]
            if problem:
                kind = "BOT LOST" if res["lost"] else "INVALID MOVE"
                print("%s: %s (seed %d). First line: %s" % (label, kind, seed, problem))
                all_ok = False
                break
        else:
            print("%s: OK, bot never lost (%d games checked over %d seeds)" % (label, games, seeds))
    print("\nResult:", "bot is unbeatable" if all_ok else "bot can still be beaten")


if __name__ == "__main__":
    main()
