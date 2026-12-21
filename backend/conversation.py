from collections import OrderedDict
from secrets import token_urlsafe
from threading import Lock


class Conversations:
    """Local demo only. Each opaque token grants access to one conversation."""
    def __init__(self):
        self.sessions = OrderedDict()
        self.lock = Lock()

    def start_turn(self, token=None):
        with self.lock:
            if not isinstance(token, str) or token not in self.sessions:
                token = token_urlsafe(32)
                self.sessions[token] = []
                if len(self.sessions) > 100:
                    self.sessions.popitem(last=False)
            self.sessions.move_to_end(token)
            return token, list(self.sessions[token])

    def remember(self, token, question, answer):
        with self.lock:
            if token in self.sessions:
                self.sessions[token] = (self.sessions[token] + [question, answer])[-6:]

    def clear(self, token):
        with self.lock:
            if isinstance(token, str):
                self.sessions.pop(token, None)
