"""Turn source code into (kind, text, line) tokens."""
import re, sys

KEYWORDS = {"if", "else", "while", "return", "int", "float"}
SPEC = [("COMMENT", r"//[^\n]*|/\*.*?\*/"), ("STRING", r'"(?:\\.|[^"\\\n])*"'),
        ("NUMBER", r"\d+(?:\.\d+)?"), ("IDENT", r"[A-Za-z_]\w*"),
        ("OP", r"==|!=|<=|>=|&&|\|\||[-+*/%=<>!]"), ("PUNCT", r"[(){};,]"),
        ("SPACE", r"\s+"), ("ERROR", r".")]
PATTERN = re.compile("|".join(f"(?P<{n}>{p})" for n, p in SPEC), re.DOTALL)


def tokenize(source):
    line = 1
    for m in PATTERN.finditer(source):
        kind, text = m.lastgroup, m.group()
        if kind == "ERROR":
            raise SyntaxError(f"line {line}: unexpected {text!r}")
        if kind not in ("SPACE", "COMMENT"):
            yield ("KEYWORD" if text in KEYWORDS else kind, text, line)
        line += text.count("\n")


if __name__ == "__main__":
    source = open(sys.argv[1]).read() if len(sys.argv) > 1 else 'int x = 10; // ten\nif (x >= 5) return x * 2;'
    for kind, text, line in tokenize(source):
        print(f"{line:3} {kind:8} {text}")
