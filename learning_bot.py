
from main import move, check_winner, check_draw, easy_bot, hard_bot, normal_bot, impossible_bot
import json
import random
import matplotlib.pyplot as plt
from pathlib import Path
import argparse

BOT_MAP = {
    "easy": easy_bot,
    "normal": normal_bot,
    "hard": hard_bot,
    "impossible": impossible_bot,
}


def table_to_tuple(table):
    return tuple(tuple(row) for row in table)


def select_move(table, state_keys, symbol, weight):
    empty_areas = [
        (row, column)
        for row in range(3)
        for column in range(3)
        if table[row][column] == " "
    ]
    weight = max(0, min(100, weight))
    choice = random.choices(["random", "good"], weights=[weight, 100 - weight], k=1)[0]

    state_key = table_to_tuple(table)
    best_moves = []

    if choice == "good" and state_key in state_keys:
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


def training_game(table, state_keys, counter, bot_symbol, lb_symbol, weight, bot_list):
    depth = 0
    moves_in_games = []
    bot = random.choice(bot_list)

    while True:
        current_table = table_to_tuple(table)

        if counter % 2 == 0:
            lb_move = select_move(table, state_keys, lb_symbol, weight)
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


def update_state_keys(
    state_keys,
    bot_list,
    train_mode=False,
    episodes=500,
    window=50,
    epsilon=0,
    alpha=0.1,
):
    win_list, draw_list, lose_list = [], [], []
    total_win, total_draw, total_lose = 0, 0, 0
    checkpoints = []

    for ep in range(1, episodes + 1):
        table = [[" " for _ in range(3)] for _ in range(3)]
        counter = random.choice([0, 1])
        bot_symbol = random.choice(["X", "O"])
        lb_symbol = "O" if bot_symbol == "X" else "X"

        moves_list, result = training_game(
            table, state_keys, counter, bot_symbol, lb_symbol, epsilon, bot_list
        )

        if result > 0:
            total_win += 1
        elif result == 0:
            total_draw += 1
        else:
            total_lose += 1

        if train_mode:
            for key_table, (r, c), symbol in moves_list:
                if symbol == lb_symbol:
                    move_key = (r, c, symbol)
                    state_keys.setdefault(key_table, {})
                    old_value = state_keys[key_table].get(move_key, 0.0)
                    state_keys[key_table][move_key] = round(
                        old_value + alpha * (result - old_value), 5
                    )

        if ep % window == 0:
            win_list.append(total_win)
            draw_list.append(total_draw)
            lose_list.append(total_lose)
            total_win, total_draw, total_lose = 0, 0, 0
            checkpoints.append(ep)

    return win_list, draw_list, lose_list, checkpoints


def test_bot(table, bot_symbol, state_keys=None, filename="state_keys.json"):
    if state_keys is None:
        state_keys = load_state_keys(filename)

    empty_areas = [
        (row, column)
        for row in range(3)
        for column in range(3)
        if table[row][column] == " "
    ]
    state_key = table_to_tuple(table)
    best_moves = []

    if state_key in state_keys:
        best_point = float("-inf")

        for (r, c, sym), point in state_keys[state_key].items():
            if sym == bot_symbol and (r, c) in empty_areas:
                if point > best_point:
                    best_moves = [(r, c)]
                    best_point = point
                elif point == best_point:
                    best_moves.append((r, c))

        if best_moves:
            return random.choice(best_moves)

    return random.choice(empty_areas)


def plot_learning(win, draw, lose, ep):
    fig, ax = plt.subplots(figsize=(15, 10))

    ax.plot(ep, win, label="Win", marker="s")
    ax.plot(ep, draw, label="Draw", marker="o")
    ax.plot(ep, lose, label="Lose", marker="^")
    ax.axhline(0, color="gray", linestyle="--", linewidth=1)

    ax.set_title("Bot Win/Draw/Lose Rates by Episodes")
    ax.set_xlabel("Episodes")
    ax.set_ylabel("Count per Window")
    ax.grid(True, linestyle="--", alpha=0.5)

    ax.legend()
    plt.tight_layout()
    plt.show()


def writefile(state_keys, filename="state_keys.json"):
    json_dict = {}
    for key_table, moves_dict in state_keys.items():
        table_str = "/".join("".join(row) for row in key_table)
        json_dict[table_str] = {
            f"{r}-{c}-{symbol}": value for (r, c, symbol), value in moves_dict.items()
        }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(json_dict, f, indent=2)


def load_state_keys(filename="state_keys.json"):
    path = Path(filename)
    if not path.exists():
        return {}

    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
        state_keys = {}
        for table_str, moves_dict in data.items():
            rows = table_str.split("/")
            table = tuple(tuple(column for column in row) for row in rows)

            move_dict = {}
            for move_keys, value in moves_dict.items():
                parts = move_keys.split("-")
                if len(parts) == 3:
                    r, c, sym = int(parts[0]), int(parts[1]), parts[2]
                    move_dict[(r, c, sym)] = float(value)
            state_keys[table] = move_dict
    return state_keys


def run_training(state_keys, train_mode, episodes, window, epsilon, alpha, filename, bot_list):
    win, draw, lose, ep = update_state_keys(
        state_keys,
        bot_list=bot_list,
        train_mode=train_mode,
        episodes=episodes,
        window=window,
        epsilon=epsilon,
        alpha=alpha,
    )
    writefile(state_keys, filename)
    return win, draw, lose, ep


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--filename", type=str, default="state_keys.json")
    parser.add_argument("--train_mode", action="store_true")
    parser.add_argument("--alpha", type=float, default=0.1)
    parser.add_argument("--epsilon", type=int, default=15)
    parser.add_argument("--episodes", type=int, default=1000)
    parser.add_argument("--window", type=int, default=100)
    parser.add_argument("--bots", nargs="+", choices=list(BOT_MAP.keys()), default=["normal"])
    args = parser.parse_args()

    bot_list = [BOT_MAP[name] for name in args.bots]
    state_keys = load_state_keys(args.filename)

    if args.train_mode:
        win, draw, lose, ep = run_training(
            state_keys=state_keys,
            train_mode=True,
            episodes=args.episodes,
            window=args.window,
            epsilon=args.epsilon,
            alpha=args.alpha,
            filename=args.filename,
            bot_list=bot_list,
        )
    else:
        win, draw, lose, ep = update_state_keys(
            state_keys=state_keys,
            bot_list=bot_list,
            train_mode=False,
            episodes=args.episodes,
            window=args.window,
            epsilon=0,
            alpha=args.alpha,
        )

    plot_learning(win, draw, lose, ep)


if __name__ == "__main__":
    main()