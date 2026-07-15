#!/usr/bin/env python3

import timeit


def create_email_filter_functions():
    # Подготавливаем данные ОДИН РАЗ
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
              'anna@live.com', 'philipp@gmail.com'] * 5

    # Внутренняя функция: цикл
    def loop_approach():
        gmails = []
        for email in emails:
            if email.endswith('@gmail.com'):
                gmails.append(email)
        return gmails

    # Внутренняя функция: list comprehension
    def comprehension_approach():
        return [email for email in emails if email.endswith('@gmail.com')]

    return loop_approach, comprehension_approach


def main():
    # Получаем "чистые" функции с захваченным emails
    loop_func, comp_func = create_email_filter_functions()

    n = 90_000_000
    time_loop = timeit.timeit(loop_func, number=n)
    time_comp = timeit.timeit(comp_func, number=n)

    if time_comp <= time_loop:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")

    times = sorted([time_comp, time_loop])
    print(f"{times[0]} vs {times[1]}")


if __name__ == '__main__':
    main()