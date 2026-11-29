def negative_between_extremes(values):
    if not values:
        raise ValueError('Массив не должен быть пустым')
    left, right = sorted((values.index(min(values)), values.index(max(values))))
    return sum(x for x in values[left + 1:right] if x < 0)


if __name__ == '__main__':
    try:
        values = [int(x) for x in input('Введите целые числа через пробел: ').split()]
        print('Сумма:', negative_between_extremes(values))
    except ValueError as exc:
        print('Ошибка:', exc)
