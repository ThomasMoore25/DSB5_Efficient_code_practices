#!/usr/bin/env python3

import timeit
import sys


def create_benchmark_functions():
    """
    Фабрика функций. Создаёт emails один раз и возвращает замыкания.
    """
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
              'anna@live.com', 'philipp@gmail.com'] * 5

    def loop_approach():
        gmails = []
        for email in emails:
            if email.endswith('@gmail.com'):
                gmails.append(email)
        return gmails

    def comprehension_approach():
        return [email for email in emails if email.endswith('@gmail.com')]

    def map_approach():
        def keep_gmail_or_none(e):
            return e if e.endswith('@gmail.com') else None
        return list(map(keep_gmail_or_none, emails))

    def filter_approach():
        return list(filter(lambda email: email.endswith('@gmail.com'), emails))

    return {
        'loop': loop_approach,
        'list_comprehension': comprehension_approach,
        'map': map_approach,
        'filter': filter_approach
    }


def main():
    # Создаём все функции ОДИН РАЗ — emails инициализируется здесь
    FUNCTIONS = create_benchmark_functions()

    if len(sys.argv) != 3:
        return

    func_name = sys.argv[1]
    try:
        number = int(sys.argv[2])
        if number <= 0:
            return
    except ValueError:
        return

    if func_name not in FUNCTIONS:
        return

    func = FUNCTIONS[func_name]
    time_taken = timeit.timeit(func, number=number)
    print(time_taken)


if __name__ == '__main__':
    main()cd