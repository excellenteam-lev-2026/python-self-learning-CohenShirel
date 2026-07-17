def piece_of_cake(prices, optionals=None, **ingredients):
    """Calculate the total price of ingredients for a recipe."""
    if optionals is None:
        optionals = []

    total_price = 0.0
    for ingredient_name, price_per_100 in prices.items():
        if ingredient_name in optionals:
            continue

        quantity = ingredients.get(ingredient_name, 0)
        total_price += (quantity / 100) * price_per_100

    return total_price


if __name__ == '__main__':
    print(piece_of_cake({'milk': 20, 'chocolate': 18}, milk=200, chocolate=100))
