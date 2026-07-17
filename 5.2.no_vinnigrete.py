import datetime
import random


def no_vinnigrete(start_date, end_date):
    """Return a random date between two dates and print a message on Mondays."""
    start = datetime.date.fromisoformat(start_date)
    end = datetime.date.fromisoformat(end_date)

    if start > end:
        start, end = end, start

    delta_days = (end - start).days
    chosen_date = start + datetime.timedelta(days=random.randint(0, delta_days))

    if chosen_date.weekday() == 0:
        print("אין לי ויניגרט!")

    return chosen_date.strftime("%Y-%m-%d")


if __name__ == '__main__':
    print(no_vinnigrete('2024-01-01', '2024-01-10'))
