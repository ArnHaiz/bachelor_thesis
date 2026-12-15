import json
import datetime
import sys

from CST import PRE_PRINT_SERVERS
from CST import BANNED_LIST
from CST import STANDARD_START_DATE
from DataAcquisition import get_from_servers
from Analytics import make_stats
from Visualise import visualise


def start():
    """ 
    Main method of the program. Handles the flow of the program.
    First, getting system arguments for user input, then getting abstracts from pre-print servers,
    then analysing and making statistics out of the data and finally visualising data.
    """

    test = len(sys.argv) > 1
    test_sd = '2025-11'
    test_ed = '2026-02'

    today = datetime.date.today()
    print(today)
    first = today.replace(day=1)
    last_month = first - datetime.timedelta(days=1)
    print(last_month)

    if test:
        s_date = test_sd
        e_date = test_ed
    else:
        s_date = STANDARD_START_DATE[:7]
        e_date = last_month.strftime("%Y-%m")


    data = get_from_servers(PRE_PRINT_SERVERS, today, s_date, e_date)
    no_none_data = [d for d in data if d is not None]

    file = open(r'./datas/abstracts.json', 'w')
    json.dump(no_none_data, file)

    if no_none_data is []:
        print("No data available. Program ended.")
        return

    stats = make_stats(BANNED_LIST, no_none_data, s_date, e_date)
    visualise(BANNED_LIST, stats)

    print('End of execution.')


if __name__ == '__main__':
    start()
