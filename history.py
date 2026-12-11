import csv
import json
from pathlib import Path

from helpers import Ask


class History:
    def __init__(self):
        self.records = []

    def add(self, tool, inputs, result):
        self.records.append({
            "no": len(self.records) + 1,
            "tool": tool, "inputs": inputs, "result": result,
        })
        print("\n answer: " + result)

    def show(self):
        if len(self.records) == 0:
            print("nothing here yet.")
        for r in self.records:
            print(str(r["no"]) + ". " + r["tool"] + " | " + r["inputs"] + " -> " + r["result"])

    def save(self):
        if len(self.records) == 0:
            print("nothing to save yet.")
            return
        kind = Ask.choice("save as json or csv? ", ["json", "csv"])
        n = 1
        filename = "ececalc_history_" + str(n) + "." + kind
        while Path(filename).exists():
            n += 1
            filename = "ececalc_history_" + str(n) + "." + kind
        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                if kind == "json":
                    json.dump(self.records, file, indent=2, ensure_ascii=False)
                else:
                    writer = csv.writer(file)
                    writer.writerow(list(self.records[0].keys()))
                    for r in self.records:
                        writer.writerow(list(r.values()))
            print("saved as", filename)
        except OSError as error:
            print("couldn't save it:", error)
