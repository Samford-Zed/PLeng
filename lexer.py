from tokens import KEYWORDS

class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}: {self.value}"


class Lexer:
    def __init__(self, text):
        self.text = text.split()

    def tokenize(self):
        tokens = []

        for word in self.text:

            if word in KEYWORDS:
                tokens.append(Token(KEYWORDS[word], word))

            elif word.isdigit():
                tokens.append(Token("NUMBER", word))

            elif word in ["=", "+", "-", "*", "/", ">", "<", "==", ":"]:
                tokens.append(Token("OPERATOR", word))

            else:
                tokens.append(Token("IDENTIFIER", word))

        return tokens