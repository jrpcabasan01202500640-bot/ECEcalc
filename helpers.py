class GoBack(Exception):
    pass


def clean(number, digits=6):
    num = round(number, digits)
    if num == int(num):
        return str(int(num))
    return str(num)


def split_words(text):
    words = []
    word = ""
    for ch in text:
        if ch == " ":
            if word != "":
                words.append(word)
                word = ""
        else:
            word += ch
    if word != "":
        words.append(word)
    return words


class Ask:
    @staticmethod
    def text(prompt):
        answer = input(prompt).strip()
        if answer.lower() == "b":
            raise GoBack
        return answer

    @classmethod
    def number(cls, prompt, positive=False, nonzero=False, minimum=None):
        while True:
            try:
                value = float(cls.text(prompt))
            except ValueError:
                print(" that's not a number, try again.")
                continue
            if value != value or abs(value) == float("inf"):
                print(" the number has to be a normal finite one.")
            elif positive and value <= 0:
                print(" it has to be more than zero.")
            elif nonzero and value == 0:
                print(" it can't be zero.")
            elif minimum is not None and value < minimum:
                print(" it can't be less than " + str(minimum) + ".")
            else:
                return value

    @classmethod
    def whole(cls, prompt, minimum=1):
        while True:
            value = cls.number(prompt)
            if value == int(value) and value >= minimum:
                return int(value)
            print(" use a whole number, at least " + str(minimum) + ".")

    @classmethod
    def choice(cls, prompt, options):
        while True:
            answer = cls.text(prompt).lower()
            if answer in options:
                return answer
            print(" pick one of these:", ", ".join(options))

    @classmethod
    def resistors(cls, minimum=2):
        count = cls.whole("how many resistors? ", minimum)
        values = []
        for i in range(1, count + 1):
            values.append(cls.number(" r" + str(i) + " (Ω): ", positive=True))
        return values
