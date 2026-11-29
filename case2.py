class Tour:
    def __init__(self, name, price):
        if price < 0:
            raise ValueError('Цена не может быть отрицательной')
        self.name, self.price = name, price

    def describe(self):
        return f'{self.name}: {self.price:.2f} руб.'

    def total(self, persons):
        if persons <= 0:
            raise ValueError('Число туристов должно быть положительным')
        return self.price * persons


class ExcursionTour(Tour):
    def __init__(self, name, price, excursion):
        super().__init__(name, price)
        self.excursion = excursion

    def describe(self):
        return super().describe() + f'; экскурсия: {self.excursion}'


if __name__ == '__main__':
    for tour in (Tour('Отдых', 10000), ExcursionTour('Экскурсионный тур', 15000, 'Музей')):
        print(tour.describe(), 'Для двух туристов:', tour.total(2))
