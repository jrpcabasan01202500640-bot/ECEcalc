class Circuits:
    @staticmethod
    def series(values):
        total = 0
        for v in values:
            total += v
        return total

    @staticmethod
    def parallel(values):
        total = 0
        for v in values:
            if v == 0:
                return 0.0
            total += 1 / v
        return 1 / total

    @staticmethod
    def tokenize(text):
        tokens = []
        number = ""
        for ch in text:
            if ch in "0123456789.":
                number += ch
            else:
                if number != "":
                    tokens.append(number)
                    number = ""
                if ch in "+|()":
                    tokens.append(ch)
                elif ch != " ":
                    raise ValueError("only use numbers, +, | and ( )")
        if number != "":
            tokens.append(number)
        return tokens

    @classmethod
    def combo(cls, expression):
        tokens = cls.tokenize(expression)
        pos = 0

        def peek():
            if pos < len(tokens):
                return tokens[pos]
            return None

        def take():
            nonlocal pos
            token = peek()
            pos += 1
            return token

        def series_part():
            values = [parallel_part()]
            while peek() == "+":
                take()
                values.append(parallel_part())
            return cls.series(values)

        def parallel_part():
            values = [item()]
            while peek() == "|":
                take()
                values.append(item())
            if len(values) == 1:
                return values[0]
            return cls.parallel(values)

        def item():
            token = take()
            if token == "(":
                value = series_part()
                if take() != ")":
                    raise ValueError("you forgot to close a bracket")
                return value
            if token is None or token in ("+", "|", ")"):
                raise ValueError("the expression looks unfinished")
            try:
                value = float(token)
            except ValueError:
                raise ValueError("bad number: " + token)
            if value <= 0:
                raise ValueError("resistance has to be more than zero")
            return value

        result = series_part()
        if peek() is not None:
            raise ValueError("something extra at the end")
        return result
