import unittest

from projects.json_validator.json_validator import validate_json


class ValidateJsonTests(unittest.TestCase):
    def test_accepts_object(self):
        self.assertEqual(validate_json('{"name": "Ada", "active": true}'), (True, None))

    def test_accepts_nested_values(self):
        self.assertEqual(validate_json('[1, {"items": [2, 3]}]'), (True, None))

    def test_rejects_trailing_comma(self):
        valid, error = validate_json('{"name": "Ada",}')
        self.assertFalse(valid)
        self.assertIn("line 1, column", error)

    def test_rejects_empty_input(self):
        valid, error = validate_json("")
        self.assertFalse(valid)
        self.assertIsNotNone(error)


if __name__ == "__main__":
    unittest.main()
