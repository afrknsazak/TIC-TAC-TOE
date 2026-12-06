from main import move, check_winner, check_draw, easy_bot, normal_bot, hard_bot, impossible_bot


def test_play(scores, counter):

    table = [[" "]*3 for i in range(3)]
    while True:

        if counter % 2 == 0:
            player = "X"
            move(table, "X", normal_bot(table, "X", "O"))
        else:
            player = "O"
            move(table, "O", hard_bot(table, "O", "X"))

        if check_winner(table, player):
            scores[player] += 1
            break

        else:
            if check_draw(table):
                scores["draw"] += 1
                break
        counter += 1


def main():
    scores = {"X": 0, "O": 0, "draw": 0}
    for i in range(100):
        if i < 50:
            test_play(scores, 0)
        elif i == 50:
            print(scores)
        else:
            test_play(scores, 1)
    print(scores)


if __name__ == "__main__":
    main()