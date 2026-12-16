import matplotlib.pyplot as plt
import numpy as np
from CST import DECISION_MONTH as DM


def visualise(words, stats):
    """
    make graphs from the statistics given and the list of banned words and save them

    :param words: list of banned words
    :param stats: the statistics to make graphs of
    """
    [nbr_paper, paper_count_per_month, word_count_per_month, paper_use_per_month, paper_ratio_per_month] = stats

    print(f'Analysed {nbr_paper} papers abstracts.')
    fig, ax = plt.subplots()
    ax.bar(word_count_per_month.keys(), word_count_per_month.values(), color='limegreen', alpha=0.68, width=1, align="edge")
    ax.hlines(paper_use_per_month.values(), xmin=np.arange(0, len(word_count_per_month.keys()), 1), xmax=np.arange(1, len(word_count_per_month.keys())+1, 1), linewidth=3.2, color='coral')
    
    x_ticks = ax.get_xticks()
    if DM in word_count_per_month.keys():
        ax.axvline(DM, color='black')
        plt.xticks([x_ticks[0], x_ticks[list(word_count_per_month).index(DM)], x_ticks[-1]])
    else:
        plt.xticks([x_ticks[0], x_ticks[-1]])

    plt.legend(['"Banned" word', 'papers using any "banned" word'])
    plt.savefig("fig1.jpg")
    plt.show(block=False)


    fig, axs = plt.subplots(2)
    print(paper_count_per_month.keys(), paper_count_per_month.values())
    axs[0].plot(paper_count_per_month.keys(), paper_count_per_month.values(), color='blue', alpha=0.55)
    axs[0].xaxis.set_visible(False)
    axs[0].set_ylim(ymin=0, ymax=max(paper_count_per_month.values())*1.1)

    axs[1].plot(paper_ratio_per_month.keys(), paper_ratio_per_month.values(), color='green')
    axs[1].set_ylim([0,1])

    x_ticks = axs[1].get_xticks()
    if DM in paper_count_per_month.keys():
        axs[0].axvline(DM, color='black')
        axs[1].axvline(DM, color='black')
        plt.xticks([x_ticks[0], x_ticks[list(paper_count_per_month).index(DM)], x_ticks[-1]])
    else:
        plt.xticks([x_ticks[0], x_ticks[-1]])

    plt.savefig('fig2.jpg')
    plt.show()

    return