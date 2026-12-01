from collections import defaultdict
from month_range import MonthRange
import re


MONTH_IN_YEAR = 12


def make_stats(words : list[str], data : list[defaultdict], s_date, e_date):
    """
    Utilize the input data to infere statistics and usefull informations.

    :param words: list of string, the words which might change bwhavior in abstracts
    :param data: the abstracts to use for analysis
    :param s_date: the first year and month from which the data has been collected
    :param e_date: the last year and month from which the data has been collected

    :return: list with the number of papers considered, the number of use of the words per month and the number of abstracts containing at least one of the words
    """

    nbr_paper = 0

    agg_data = defaultdict(list)
    word_count_per_month = defaultdict(int)
    paper_count_per_month = defaultdict(list)

    months = MonthRange.parse([s_date, e_date]).split()
    nbr_month = len(months)

    f = open("./datas/stats.txt", "w")

    for i in range(nbr_month):
        date = str(months[i])

        date_data = []
        for d in data:
            if d.__contains__(date) and d[date] is not None:
                date_data += d[date]

        single_data = list(set(date_data))
        agg_data[date] = single_data

        nbr_paper += len(single_data)
        s = sum(sum([hits(s, words[j]) for j in range(len(words))]) for s in single_data)
        pprs = len([abstract for abstract in agg_data[date] if hits_hot_one(abstract, words)])
        word_count_per_month[date] = s
        paper_count_per_month[date] = pprs

        f.write(f"{date}:{s},{pprs},{len(single_data)}\n")


    f.write(f"nbr_paper={nbr_paper}\n")
    f.close()
    return [nbr_paper, dict(word_count_per_month), dict(paper_count_per_month)]


def hits(text, w):
    return bool(re.search(r'\b'+re.escape(w) + r'\b', text, re.IGNORECASE))


def hits_hot_one(text, words):
    for w in words:
        if bool(re.search(r'\b'+re.escape(w) + r'\b', text, re.IGNORECASE)):
            return True

    return False