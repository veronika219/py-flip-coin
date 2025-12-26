from random import choice
import numpy as np
import matplotlib.pyplot as plt


# ключ має бути кількість орлів за 10 підкидань, а значення — скільки разів це трапилося.
def flip_coin():
    result = {i: i for i in range(11)}

    for _ in range(10000):
        heads = 0
        for i in range(10):
            if choice(["heads", "tails"]) == "heads":
                heads += 1
        result[heads] += 1

    percent_dict = {}
    for i in result:
        percent_dict[i] = round(result[i] / 10000 * 100, 2)

    return percent_dict


def draw_gaussian_distribution_graph():
    dict_ = flip_coin()

    x = np.array([i for i in dict_.keys()])
    y = np.array([i for i in dict_.values()])

    plt.plot(x, y)
