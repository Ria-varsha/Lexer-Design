import re
import pandas as pd
import os

# -----------------------------
# Token Definitions
# -----------------------------
KEYWORDS = {"int", "if", "else", "while", "return", "for"}
OPERATORS = ["==", "!=", ">=", "<=", "+", "-", "*", "/", "=", ">", "<"]
SEPARATORS = {"(", ")", "{", "}", ";", ","}

OPERATORS = sorted(OPERATORS, key=len, reverse=True)

# -----------------------------
# Lexer Function
# -----------------------------
def lexer(code):
    result = []
    pattern = r'==|!=|>=|<=|[a-zA-Z_]\w*|\d+|[^\s]'
    lines = code.split("\n")

    for line_no, line in enumerate(lines, start=1):
        raw_tokens = re.findall(pattern, line)

        for token in raw_tokens:
            if token in KEYWORDS:
                token_type = "Keyword"
            elif token in OPERATORS:
                token_type = "Operator"
            elif token.isdigit():
                token_type = "Literal"
            elif token in SEPARATORS:
                token_type = "Separator"
            elif re.match(r'^[a-zA-Z_]\w*$', token):
                token_type = "Identifier"
            else:
                token_type = "Unknown"

            result.append((token, token_type, line_no))

    return result


# -----------------------------
# MAIN PROGRAM
# -----------------------------
def main():
    print("Choose Input Method:")
    print("1. Read from sample.c")
    print("2. Enter code manually")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        with open("sample.c", "r") as f:
            code = f.read()
        run_name = "sample.c"
    else:
        print("Enter your code (end with empty line):")
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        code = "\n".join(lines)
        run_name = input("Enter name for this run (e.g., test1): ")

    tokens = lexer(code)

    df = pd.DataFrame(tokens, columns=["Token", "Type", "Line"])

    # Add run identifier column
    df["Run"] = run_name

    # Rearrange columns
    df = df[["Run", "Token", "Type", "Line"]]

    print("\nToken Table:\n")
    print(df)

    # Save to CSV (append mode)
    file_exists = os.path.isfile("output.csv")
    df.to_csv("output.csv", mode='a', header=not file_exists, index=False)

    print("\nOutput appended to output.csv")


if __name__ == "__main__":
    main()