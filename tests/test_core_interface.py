
import unittest

from crypto.core import (
    setup,
    split,
    add_shares,
    reconstruct,
    encode_vector,
    decode_vector,
)


class TestCoreInterface(unittest.TestCase):

    def setUp(self):
        self.params = setup(3, 5, 4, 100000)

    def test_setup(self):
        self.assertEqual(self.params.t, 3)
        self.assertEqual(self.params.n, 5)
        self.assertEqual(self.params.k, 4)
        self.assertEqual(self.params.B, 100000)
        self.assertEqual(self.params.p, 2**127 - 1)

    def test_split_and_reconstruct(self):
        secret = 42
        shares = split(
            secret,
            self.params.t,
            self.params.n,
            self.params.p
        )

        self.assertEqual(len(shares), 5)
        self.assertEqual(
            reconstruct(
                shares[:3],
                self.params.t,
                self.params.p
            ),
            secret
        )

    def test_add_shares(self):
        a = (1, 20)
        b = (1, 30)

        result = add_shares(a, b, self.params.p)

        self.assertEqual(result, (1, 50))

    def test_vector_codec(self):
        vector = [10, 20, 30, 40]

        encoded = encode_vector(vector, self.params.B)
        decoded = decode_vector(
            encoded,
            self.params.B,
            self.params.k
        )

        self.assertEqual(decoded, vector)


if __name__ == "__main__":
    unittest.main(verbosity=2)
