#!/usr/bin/env python3

import timeit


def create_benchmark_functions():
    # Подготавливаем данные ОДИН РАЗ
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

    return loop_approach, comprehension_approach, map_approach


def main():
    loop_func, comp_func, map_func = create_benchmark_functions()

    n = 90_000_000
    time_loop = timeit.timeit(loop_func, number=n)
    time_comp = timeit.timeit(comp_func, number=n)
    time_map = timeit.timeit(map_func, number=n)

    min_time = min(time_loop, time_comp, time_map)
    if min_time == time_map:
        print("it is better to use a map")
    elif min_time == time_comp:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")

    times = sorted([time_loop, time_comp, time_map])
    print(f"{times[0]} vs {times[1]} vs {times[2]}")


    # print("\nРезультаты для проверки:")
    # print("Результат loop:", loop_func())
    # print("Результат comprehension:", comp_func())
    # print("Результат map:", map_func())

if __name__ == '__main__':
    main()
