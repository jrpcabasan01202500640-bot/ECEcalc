class ColorCode:
    DIGITS = ["black", "brown", "red", "orange", "yellow",
              "green", "blue", "violet", "gray", "white"]
    MULTIPLIERS = {"black": 1, "brown": 10, "red": 100, "orange": 1000,
                   "yellow": 10000, "green": 100000, "blue": 1000000,
                   "violet": 10000000, "gray": 100000000, "white": 1000000000,
                   "gold": 0.1, "silver": 0.01}
    ORDERED = [["silver", 0.01], ["gold", 0.1], ["black", 1], ["brown", 10],
               ["red", 100], ["orange", 1000], ["yellow", 10000],
               ["green", 100000], ["blue", 1000000], ["violet", 10000000],
               ["gray", 100000000], ["white", 1000000000]]
    TOLERANCES = {"brown": 1, "red": 2, "green": 0.5, "blue": 0.25,
                  "violet": 0.1, "gray": 0.05, "gold": 5, "silver": 10}

    @classmethod
    def digit_of(cls, color):
        for i in range(len(cls.DIGITS)):
            if cls.DIGITS[i] == color:
                return i
        return -1

    @classmethod
    def decode(cls, bands):
        if len(bands) != 4 and len(bands) != 5:
            raise ValueError("you need 4 or 5 bands")
        digit_count = len(bands) - 2
        multiplier = bands[digit_count]
        tolerance = bands[digit_count + 1]
        base = 0
        for i in range(digit_count):
            if bands[i] not in cls.DIGITS:
                raise ValueError("one of the digit colors is wrong")
            base = base * 10 + cls.digit_of(bands[i])
        if multiplier not in cls.MULTIPLIERS:
            raise ValueError("the multiplier color is wrong")
        if tolerance not in cls.TOLERANCES:
            raise ValueError("the tolerance color is wrong")
        return base * cls.MULTIPLIERS[multiplier], cls.TOLERANCES[tolerance]

    @classmethod
    def generate(cls, ohms):
        for pair in cls.ORDERED:
            color = pair[0]
            multiplier = pair[1]
            base = round(ohms / multiplier)
            if 10 <= base <= 99:
                bands = [cls.DIGITS[base // 10], cls.DIGITS[base % 10], color, "gold"]
                return bands, base * multiplier
        base = round(ohms / 0.01)
        if 1 <= base <= 9:
            return ["black", cls.DIGITS[base], "silver", "gold"], base * 0.01
        raise ValueError("that value is out of range for the color code")
