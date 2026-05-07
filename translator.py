import sys
from parser import Parser

def translate_line(line):

    stripped = line.strip()

    if stripped.startswith("kaa"):
        return stripped.replace("kaa", "", 1).strip()

    elif stripped.startswith("agarsiisi"):
        value = stripped.replace("agarsiisi", "", 1).strip()
        return f"print({value})"

    elif stripped.startswith("yoo"):
        condition = stripped.replace("yoo", "", 1).replace(":", "").strip()
        return f"if {condition}:"

    elif stripped.startswith("tahe_male"):
        return "else:"

    elif stripped.startswith("hanga"):
        condition = stripped.replace("hanga", "", 1).replace(":", "").strip()
        return f"while {condition}:"

    elif stripped.startswith("hojii"):
        rest = stripped.replace("hojii", "", 1).strip()
        return f"def {rest}"

    elif stripped.startswith("deebisi"):
        value = stripped.replace("deebisi", "", 1).strip()
        return f"return {value}"

    return stripped


def translate_file(input_file):

    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    parser = Parser(lines)
    parser.parse()

    output_lines = []

    for line in lines:

        indent = len(line) - len(line.lstrip())
        translated = translate_line(line)

        output_lines.append(" " * indent + translated)

    output_file = input_file.replace(".yl", ".py")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))

    print(f"Translated → {output_file}")


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Fakkeenya: python translator.py test1.yl")
    else:
        translate_file(sys.argv[1])