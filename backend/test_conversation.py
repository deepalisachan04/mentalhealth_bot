import unittest
from conversation import Conversations


class TestConversation(unittest.TestCase):
    def test_followup(self):
        c = Conversations()
        token, _ = c.start_turn()
        c.remember(token, "hello", "hi")
        self.assertEqual(c.start_turn(token)[1], ["hello", "hi"])

    def test_isolation_and_reset(self):
        c = Conversations()
        token, _ = c.start_turn()
        c.remember(token, 1, 2)
        self.assertEqual(c.start_turn("other")[1], [])
        c.clear(token)
        self.assertEqual(c.start_turn(token)[1], [])

    def test_bound(self):
        c = Conversations()
        token, _ = c.start_turn()
        for n in range(5):
            c.remember(token, n, n)
        self.assertEqual(c.start_turn(token)[1], [2, 2, 3, 3, 4, 4])
