from collections import defaultdict
from month_range import Month, MonthRange
import re


MONTH_IN_YEAR = 12


def make_stats(words : list[str], data : list[defaultdict], s_date, e_date):
    """
    Utilize the input data to infere statistics and usefull informations.

    :param words: list of string, the words which might change bwhavior in abstracts
    :param data: the abstracts to use for analysis
    :param s_date: the first year and month from which the data has been collected
    :param e_date: the last year and month from which the data has been collected

    :return: #TODO 
    """

    agg_data = defaultdict(list)
    word_count_per_month = defaultdict(int)
    paper_count_per_month = defaultdict(list)

    months = MonthRange.parse([s_date, e_date]).split()
    nbr_month = len(months)

    for i in range(nbr_month):
        date = str(months[i])

        date_data = []
        for d in data:
            if d.__contains__(date):
                date_data += d[date]

        single_data = list(set(date_data))
        agg_data[date] = single_data

        # TODO correct counting in word_count_per_month, fix regex I guess
        word_count_per_month[date] = sum([hits(s, words[j]) for j in range(len(words))] for s in single_data)
        paper_count_per_month[date] = len([abstract for abstract in agg_data[date] if hits_hot_one(abstract, words)])

    nbr_paper = len(single_data)


    return [nbr_paper, dict(word_count_per_month), dict(paper_count_per_month)]


def hits(text, w):
    return bool(re.search(r'\b'+re.escape(w) + r'\b', text, re.IGNORECASE))


def hits_hot_one(text, words):
    for w in words:
        if bool(re.search(r'\b'+re.escape(w) + r'\b', text, re.IGNORECASE)):
            print(f'{w} : True')
            return True

    return False