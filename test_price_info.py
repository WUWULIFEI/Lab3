from price_info import cost_of_fruits
from price_info import total_cost_shopping

def test_cost_fruit():
    assert(cost_of_fruits('apple', 10)==12.0)
    assert(total_cost_shopping()==9.9)