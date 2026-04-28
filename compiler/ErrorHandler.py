
class Errors:
    def __init__(self):
        self.errors = []
    def add(self, token, message):
        self.errors.append(f"line {token.line}:{token.column} - {message}")
    def is_valid(self):
        if len(self.errors) == 0:
            return True
        for error in self.errors:
            print(error)
        return False