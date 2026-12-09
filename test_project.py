import unittest
from runtime import SPEC, evaluate


class ExampleTests(unittest.TestCase):
    def test_decisions(self):
        cases = [(SPEC["input"], {'ask': 'When should it launch?', 'missing_field': 'deadline'}), (dict(SPEC["input"], **SPEC["alternative"]), {'ready_for_kickoff': {'audience': 'US carriers', 'goal': 'Book demos', 'deadline': 'January 20'}})]
        for data, expected in cases:
            with self.subTest(data=data):
                result = evaluate(data)["result"]
                for key in []:
                    result = result[key]
                self.assertEqual(result, expected)

    def test_missing_fields(self):
        with self.assertRaises(ValueError):
            evaluate({})


if __name__ == "__main__":
    unittest.main()
