"""Custom extension: framed FIGlet banners (branch feature/boxed-banner)."""
from pyfiglet import figlet_format

MAX_TEXT_LEN = 40


def boxed(text, font="standard", border="#", padding=1):
    # input validation: kötüye kullanımı engeller
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-empty string")
    if len(text) > MAX_TEXT_LEN:
        raise ValueError(f"text longer than {MAX_TEXT_LEN} characters")
    if not isinstance(border, str) or len(border) != 1:
        raise ValueError("border must be a single character")
    if not isinstance(padding, int) or not 0 <= padding <= 5:
        raise ValueError("padding must be an int between 0 and 5")

    art = figlet_format(text, font=font).rstrip("\n").split("\n")
    width = max(len(line) for line in art)
    pad = " " * padding
    edge = border * (width + 2 * padding + 2)
    blank = border + " " * (width + 2 * padding) + border
    body = [f"{border}{pad}{line.ljust(width)}{pad}{border}" for line in art]
    return "\n".join([edge, blank, *body, blank, edge])