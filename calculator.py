from circuits import Circuits
from colorcode import ColorCode
from helpers import Ask, clean, split_words
from history import History


class App:
    def __init__(self):
        self.history = History()
        self.menu = {
            "1": ("Ohm's Law Solver", self.ohms_law),
            "2": ("Electrical Power", self.power),
            "3": ("Electrical Energy", self.energy),
            "4": ("Series Circuit", self.series),
            "5": ("Parallel Circuit", self.parallel),
            "6": ("Combination Circuit", self.combination),
            "7": ("Current Divider", self.current_divider),
            "8": ("Resistor Color Decoder", self.decoder),
            "9": ("Resistor Color Generator", self.generator),
            "10": ("Battery Configuration", self.battery),
            "11": ("Electrical Unit Converter", self.electrical_units),
            "12": ("Power Unit Converter", self.power_units),
            "13": ("Calculation History", self.history.show),
            "14": ("Save Calculations", self.history.save),
        }

    def ohms_law(self):
        target = Ask.choice("solve for v, i or r? ", ["v", "i", "r"])
        match target:
            case "v":
                i = Ask.number("current (A): ")
                r = Ask.number("resistance (Ω): ", positive=True)
                inputs = "I=" + clean(i) + " A, R=" + clean(r) + " Ω"
                result = "V = " + clean(i * r) + " V"
            case "i":
                v = Ask.number("voltage (V): ")
                r = Ask.number("resistance (Ω): ", positive=True)
                inputs = "V=" + clean(v) + " V, R=" + clean(r) + " Ω"
                result = "I = " + clean(v / r) + " A"
            case _:
                v = Ask.number("voltage (V): ", nonzero=True)
                i = Ask.number("current (A): ", nonzero=True)
                if v / i < 0:
                    print(" voltage and current need the same sign.")
                    return
                inputs = "V=" + clean(v) + " V, I=" + clean(i) + " A"
                result = "R = " + clean(v / i) + " Ω"
        self.history.add("ohm's law", inputs, result)

    def power(self):
        print("1) p = v x i   2) p = i² x r   3) p = v² / r")
        formula = Ask.choice("which one? ", ["1", "2", "3"])
        match formula:
            case "1":
                v = Ask.number("voltage (V): ")
                i = Ask.number("current (A): ")
                inputs = "V=" + clean(v) + " V, I=" + clean(i) + " A"
                p = v * i
            case "2":
                i = Ask.number("current (A): ")
                r = Ask.number("resistance (Ω): ", positive=True)
                inputs = "I=" + clean(i) + " A, R=" + clean(r) + " Ω"
                p = i ** 2 * r
            case _:
                v = Ask.number("voltage (V): ")
                r = Ask.number("resistance (Ω): ", positive=True)
                inputs = "V=" + clean(v) + " V, R=" + clean(r) + " Ω"
                p = v ** 2 / r
        self.history.add("power", inputs, "P = " + clean(p) + " W")

    def energy(self):
        p = Ask.number("power (W): ", minimum=0)
        t = Ask.number("time (hours): ", minimum=0)
        self.history.add("energy",
                         "P=" + clean(p) + " W, t=" + clean(t) + " h",
                         "E = " + clean(p * t) + " Wh (" + clean(p * t / 1000) + " kWh)")

    def series(self):
        values = Ask.resistors()
        self.history.add("series", str(values) + " Ω",
                         "total = " + clean(Circuits.series(values)) + " Ω")

    def parallel(self):
        values = Ask.resistors()
        self.history.add("parallel", str(values) + " Ω",
                         "total = " + clean(Circuits.parallel(values)) + " Ω")

    def combination(self):
        print("use + for series and | for parallel, like 100 + (220 | 330)")
        expression = Ask.text("circuit: ")
        total = Circuits.combo(expression)
        self.history.add("combination", expression, "equivalent = " + clean(total) + " Ω")

    def current_divider(self):
        total = Ask.number("total current (A): ")
        values = Ask.resistors()
        equivalent = Circuits.parallel(values)
        parts = []
        for n in range(len(values)):
            current = total * equivalent / values[n]
            parts.append("I" + str(n + 1) + " = " + clean(current) + " A")
        self.history.add("current divider",
                         "I=" + clean(total) + " A, R=" + str(values) + " Ω",
                         ", ".join(parts))

    def decoder(self):
        print("type 4 or 5 colors with spaces, like: brown black red gold")
        text = Ask.text("bands: ").lower().replace("grey", "gray")
        ohms, tolerance = ColorCode.decode(split_words(text))
        self.history.add("color decoder", text,
                         clean(ohms) + " Ω ±" + str(tolerance) + "%")

    def generator(self):
        ohms = Ask.number("resistance (Ω): ", positive=True)
        bands, actual = ColorCode.generate(ohms)
        note = ""
        if abs(actual - ohms) > 1e-9 * abs(ohms):
            note = " (rounded to " + clean(actual) + " Ω)"
        self.history.add("color generator", clean(ohms) + " Ω",
                         " - ".join(bands) + note)

    def battery(self):
        print("this assumes all the batteries are the same.")
        mode = Ask.choice("series or parallel? ", ["series", "parallel"])
        count = Ask.whole("how many batteries? ")
        v = Ask.number("voltage of one (V): ", positive=True)
        ah = Ask.number("capacity of one (Ah): ", positive=True)
        total_v = v
        total_ah = ah
        if mode == "series":
            total_v = v * count
        else:
            total_ah = ah * count
        self.history.add("battery",
                         str(count) + " x " + clean(v) + " V " + clean(ah) + " Ah in " + mode,
                         clean(total_v) + " V, " + clean(total_ah) + " Ah")

    def convert(self, tool, symbol):
        prefixes = {"u": 1e-6, "m": 1e-3, "": 1, "k": 1e3, "M": 1e6}
        factors = {}
        for prefix, factor in prefixes.items():
            factors[prefix + symbol] = factor
        print("units (case matters, u = micro):", ", ".join(factors.keys()))

        def ask_unit(prompt):
            while True:
                unit = Ask.text(prompt)
                if unit in factors:
                    return unit
                print(" i don't know that unit.")

        source = ask_unit("from: ")
        target = ask_unit("to: ")
        value = Ask.number("value: ")
        result = value * factors[source] / factors[target]
        self.history.add(tool, clean(value) + " " + source,
                         clean(result, 10) + " " + target)

    def electrical_units(self):
        print("1) voltage   2) current   3) resistance")
        kind = Ask.choice("which one? ", ["1", "2", "3"])
        match kind:
            case "1":
                symbol = "V"
            case "2":
                symbol = "A"
            case _:
                symbol = "ohm"
        self.convert("unit converter", symbol)

    def power_units(self):
        self.convert("power converter", "W")

    def run(self):
        while True:
            print("\n===== ececalc =====")
            for key in self.menu.keys():
                label = key
                if len(key) == 1:
                    label = " " + key
                print(label + ". " + self.menu[key][0])
            print(" 0. Exit")
            try:
                option = input("pick one: ").strip()
                if option == "0":
                    break
                if option not in self.menu:
                    print("that's not on the menu.")
                    continue
                print("(type b to go back)")
                self.menu[option][1]()
            except GoBack:
                continue
            except (ValueError, ArithmeticError) as error:
                print("oops:", error)
            except (KeyboardInterrupt, EOFError):
                break
        print("\nbye!")
