"""Reads cars from the console and prints them."""

from car import Car


def main():
    """
    Reads brand, model and year of construction of several cars until an empty brand is entered.
    Afterwards the year of construction, brand and model of each car are printed.
    :return: None
    """
    car_list = []
    while True:
        brand = input('Marke > ')
        if brand == '':
            break
        model = input('Modell > ')
        construction = input('Baujahr > ')
        car_list.append(Car(brand, model, construction))

    for car in car_list:
        print(car.construction)
        print(car.brand)
        print(car.model)


if __name__ == '__main__':
    main()
