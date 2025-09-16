# lambda function to apply 8% tax to a price
# my IDE keeps convertuing it to a regular function, but i had written apply_tax = lambda price: price * 1.08
def apply_tax(price): return price * 1.08


def apply_discount(func):
    def wrapper(price, *args, **kwargs):
        if price > 100.0:  # apply 10% discount only if price > 100
            discounted_price = price * 0.9  # 10% discount
        else:
            discounted_price = price  # no discount if price <= 100

        # call the original function with the (possibly discounted) price
        return func(discounted_price, *args, **kwargs)
    return wrapper


def price_generator(prices, processing_function):
    for price in prices:  # apply the function to each price and yield the result
        yield processing_function(price)
