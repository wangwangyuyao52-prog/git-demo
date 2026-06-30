"""
calc_sum 函数的测试用例
遵循 TDD 原则：测试先行，确保每个测试在实现前都先失败
"""
import unittest
from sum_new import calc_sum


class TestCalcSum(unittest.TestCase):
    """calc_sum 函数单元测试"""

    def test_two_positive_integers(self):
        """两个正整数相加"""
        self.assertEqual(calc_sum(3, 5), 8)

    def test_two_floats(self):
        """两个浮点数相加"""
        self.assertAlmostEqual(calc_sum(2.5, 3.5), 6.0)

    def test_int_and_float(self):
        """整数与浮点数混合相加"""
        self.assertAlmostEqual(calc_sum(2, 3.5), 5.5)

    def test_negative_numbers(self):
        """负数相加"""
        self.assertEqual(calc_sum(-5, -3), -8)
        self.assertEqual(calc_sum(-5, 3), -2)

    def test_zero_values(self):
        """零值相加"""
        self.assertEqual(calc_sum(0, 0), 0)
        self.assertEqual(calc_sum(0, 5), 5)
        self.assertEqual(calc_sum(5, 0), 5)

    def test_large_numbers(self):
        """大数相加"""
        self.assertEqual(calc_sum(10**10, 10**10), 2 * 10**10)

    def test_rejects_string_first_arg(self):
        """第一个参数为字符串时抛出 TypeError"""
        with self.assertRaises(TypeError):
            calc_sum("1", 2)

    def test_rejects_string_second_arg(self):
        """第二个参数为字符串时抛出 TypeError"""
        with self.assertRaises(TypeError):
            calc_sum(1, "2")

    def test_rejects_both_strings(self):
        """两个参数均为字符串时抛出 TypeError"""
        with self.assertRaises(TypeError):
            calc_sum("hello", "world")

    def test_rejects_list(self):
        """列表参数抛出 TypeError"""
        with self.assertRaises(TypeError):
            calc_sum([1, 2], [3, 4])

    def test_rejects_none(self):
        """None 参数抛出 TypeError"""
        with self.assertRaises(TypeError):
            calc_sum(None, 5)

    def test_rejects_dict(self):
        """字典参数抛出 TypeError"""
        with self.assertRaises(TypeError):
            calc_sum({"a": 1}, {"b": 2})

    def test_rejects_bool(self):
        """布尔值参数抛出 TypeError（bool 是 int 的子类，需要特殊处理）"""
        with self.assertRaises(TypeError):
            calc_sum(True, False)


if __name__ == "__main__":
    unittest.main()