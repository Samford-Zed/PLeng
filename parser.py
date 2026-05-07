class Parser:
    def __init__(self, lines):
        self.lines = lines

    def parse(self):
        parsed = []

        for line in self.lines:

            stripped = line.strip()

            if stripped.startswith("kaa"):
                parsed.append(("ASSIGN", stripped))

            elif stripped.startswith("agarsiisi"):
                parsed.append(("PRINT", stripped))

            elif stripped.startswith("yoo"):
                parsed.append(("IF", stripped))

            elif stripped.startswith("tahe_male"):
                parsed.append(("ELSE", stripped))

            elif stripped.startswith("hanga"):
                parsed.append(("WHILE", stripped))

            elif stripped.startswith("hojii"):
                parsed.append(("FUNCTION", stripped))

            elif stripped.startswith("deebisi"):
                parsed.append(("RETURN", stripped))

        return parsed