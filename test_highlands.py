import unittest
from pos_logic import calculate_total, add_to_order, current_order, InvalidQuantityError

class TestHighlandsPOS(unittest.TestCase):

    def setUp(self):
        current_order.clear()

    def test_calculate_total(self):
        mock_order = [
            {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2},
            {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1}
        ]
        result = calculate_total(mock_order)
        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        with self.assertRaises(InvalidQuantityError):
            add_to_order("P1", -1)

if __name__ == "__main__":
    unittest.main()