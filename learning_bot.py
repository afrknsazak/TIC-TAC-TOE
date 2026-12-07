from main import move, check_winner, check_draw, easy_bot, hard_bot, normal_bot
import json
import random
import matplotlib.pyplot as plt
from pathlib import Path


def table_to_tuple(table):
    return tuple([tuple(row) for row in table])


def select_move(table, state_keys, symbol):

    empty_areas = [(row, column) for row in range(3) for column in range(3) if table[row][column] == " "]
    random_move = random.choices(["random", "good"], weights=[25, 75], k=1)[0]

    # to test
    # random_move = "good"

    state_key = table_to_tuple(table)
    best_moves = []

    if random_move == "good" and state_key in state_keys:
        best_point = float("-inf")

        for (r, c, sym), point in state_keys[state_key].items():
            if sym == symbol and (r, c) in empty_areas:
                if point > best_point:
                    best_moves = [(r, c)]
                    best_point = point
                elif point == best_point:
                    best_moves.append((r, c))
        if best_moves:
            return random.choice(best_moves)

    return random.choice(empty_areas)


def training_game(table, state_keys, counter, bot_symbol, lb_symbol):
    depth = 0
    moves_in_games = []
    bot = random.choice([easy_bot, normal_bot, hard_bot])
    while True:
        current_table = table_to_tuple(table)

        if counter % 2 == 0:
            lb_move = select_move(table, state_keys, lb_symbol)
            moves_in_games.append((current_table, lb_move, lb_symbol))
            move(table, lb_symbol, lb_move)

            if check_winner(table, lb_symbol):
                return moves_in_games, 10 - depth

        else:

            bot_move = bot(table, bot_symbol, lb_symbol)
            moves_in_games.append((current_table, bot_move, bot_symbol))
            move(table, bot_symbol, bot_move)

            if check_winner(table, bot_symbol):
                return moves_in_games, depth - 10

        if check_draw(table):
            return moves_in_games, 0

        counter += 1
        depth += 1


def update_state_keys(state_keys, episodes=500, window=50):
    alpha = 0.07
    win_list, draw_list, lose_list = [], [], []
    total_win, total_draw, total_lose = 0, 0, 0
    checkpoints = []

    for ep in range(1, episodes+1):
        table = [[" " for _ in range(3)] for _ in range(3)]
        counter = random.choice([0, 1])
        bot_symbol = random.choice(["X", "O"])

        lb_symbol = "O" if bot_symbol == "X" else "X"
        moves_list, result = training_game(table, state_keys, counter, bot_symbol, lb_symbol)
        if result > 0:
            total_win += 1
        elif result == 0:
            total_draw += 1
        else:
            total_lose += 1

        for key_table, (r, c), symbol in moves_list:
            if symbol == lb_symbol:
                move_key = (r, c, symbol)
                state_keys.setdefault(key_table, {})
                old_value = state_keys[key_table].get(move_key, 0.0)
                state_keys[key_table][move_key] = round(old_value + alpha * (result-old_value), 5)

        if ep % window == 0:
            win_list.append(total_win)
            draw_list.append(total_draw)
            lose_list.append(total_lose)
            total_win, total_draw, total_lose = 0, 0, 0
            checkpoints.append(ep)

    return win_list, draw_list, lose_list, checkpoints


def plot_learning(win, draw, lose, ep):

    fig, ax = plt.subplots(figsize=(15, 10))

    ax.plot(ep, win, label="Win", marker="s")
    ax.plot(ep, draw, label="Draw", marker="o")
    ax.plot(ep, lose, label="Lose", marker="^")
    ax.axhline(0, color="gray", linestyle="--", linewidth=1)

    ax.set_title("bot win/draw/lose rates by episodes")
    ax.set_xlabel("episodes")
    ax.set_ylabel("win/draw/lose")
    ax.grid(True, linestyle="--", alpha=0.5)

    ax.legend()
    plt.tight_layout()
    plt.show()


def writefile(state_keys, filename="state_keys.json"):
    json_dict = {}
    # {(X, ,O)( , , )( , , ): (1, 2, X): 10} -> "X O/  /  ": {"0-2-O": 0.6},"
    for key_table, moves_dict in state_keys.items():
        table_str = "/".join("".join(row) for row in key_table)
        json_dict[table_str] = {f"{r}-{c}-{symbol}": value for (r, c, symbol), value in moves_dict.items()}

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(json_dict, f, indent=2)


def load_state_keys(filename="state_keys.json"):
    path = Path(filename)
    if not path.exists():
        return {}

    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
        state_keys = {}
        # "   / X O /    " -> ((' ', ' ', ' '), ('X', 'O', ' '), (' ', ' ', ' '))
        for table_str, moves_dict in data.items():
            rows = table_str.split("/")
            table = tuple(tuple(column for column in row) for row in rows)

            # "0-1-X" -> (0, 1, "X")
            move_dict = {}
            for move_keys, value in moves_dict.items():
                parts = move_keys.split("-")
                if len(parts) == 3:
                    r, c, sym = int(parts[0]), int(parts[1]), parts[2]
                    move_dict[(r, c, sym)] = float(value)
            state_keys[table] = move_dict
    return state_keys


def run_training(episodes=5000, window=100, filename="state_keys.json",):
    state_keys = load_state_keys(filename)  # Varsa kaldığı yerden devam eder
    win, draw, lose, ep = update_state_keys(state_keys, episodes=episodes, window=window)
    writefile(state_keys, filename)
    return win, draw, lose, ep


def main():
    # to training
    # win, draw, lose, ep = run_training(5000, 1000)

    # test for trained bot
    state_keys = load_state_keys("state_keys.json")
    win, draw, lose, ep = update_state_keys(state_keys)

    plot_learning(win, draw, lose, ep)


if __name__ == "__main__":
    main()
