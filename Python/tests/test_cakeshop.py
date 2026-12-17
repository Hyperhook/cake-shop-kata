from cakeshop.cakeshop import order


def test_a_small_cake_ordered_monday_is_delivered_wednesday():
    result = order("small")
