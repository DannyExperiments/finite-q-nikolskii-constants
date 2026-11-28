"""Illustrate one translation scan with a normalized sinc⁴ window kernel."""

from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = (950, 620)
P, Q, A = 0.7, 2, 32
DX = 0.005
X = [i * DX for i in range(-600, 601)]
SHIFTS = [i / 60 for i in range(60)]
BACKGROUND = "#111b2c"
INK = "#f1f6fc"
MUTED = "#a4bbd2"
WINDOW = "#7ce3b4"
P_COLOR = "#fec768"
Q_COLOR = "#84aaff"


def sinc(argument):
    return sin(argument) / argument if argument else 1.0


# ∫ sinc(x)^4 dx = 2π/3 on R. This scaling gives ∫K_A=1 and type A.
def window(x):
    return DX * sum(3 * A / (8 * pi) * sinc(A * (x - j * DX) / 4) ** 4
                    for j in range(-100, 100))


def periodic(x):
    return 1 + 0.55 * cos(2 * pi * x) + 0.15 * sin(4 * pi * x)


def errors(r, weights):
    exact_period_mass = DX * sum(periodic(i * DX) ** r for i in range(200))
    error_weights = [abs(w ** r - float(-0.5 <= x < 0.5)) for x, w in zip(X, weights)]
    return [DX * sum(periodic(x + shift) ** r * w for x, w in zip(X, error_weights))
            / exact_period_mass for shift in SHIFTS]


def text(draw, where, message, size, color=INK):
    draw.text(where, message, fill=color, font=ImageFont.load_default(size=size))


def render(index, weights, ep, eq, bound, selected):
    image = Image.new("RGB", SIZE, BACKGROUND)
    draw = ImageDraw.Draw(image)
    text(draw, (45, 28), "One translation preserves both norm integrals", 32)
    text(draw, (46, 80), "Example with p = 0.7 and q = 2  ·  sampled over one period", 22, MUTED)
    left, right = 60, 890
    draw.rectangle((left + 2 * (right - left) // 6, 132, left + 4 * (right - left) // 6, 310),
                   fill="#213755")

    def plot_x(value):
        return left + (value + 1.5) * (right - left) / 3

    central = [(x, w) for x, w in zip(X, weights) if -1.5 <= x <= 1.5]
    draw.line([(plot_x(x), 301 - 76 * periodic(x + SHIFTS[index])) for x, _ in central],
              fill=INK, width=3)
    draw.line([(plot_x(x), 301 - 76 * w) for x, w in central], fill=WINDOW, width=4)
    text(draw, (63, 321), "Periodic input F(t+s)", 19)
    text(draw, (346, 321), "Window W(t) around one period", 19, WINDOW)
    text(draw, (45, 375), "Relative p- and q-mass errors across the scan", 21)
    sums = [p + q for p, q in zip(ep, eq)]
    largest = max(sums) * 1.15

    def error_point(i, value):
        return left + (right - left) * i / (len(SHIFTS) - 1), 541 - 115 * value / largest

    draw.line([error_point(0, bound), error_point(59, bound)], fill=MUTED, width=2)
    draw.line([error_point(i, y) for i, y in enumerate(sums)], fill=WINDOW, width=3)
    text(draw, (63, 404), "p-error + q-error", 16, WINDOW)
    text(draw, (243, 404), "Horizontal line: mean combined error", 16, MUTED)
    cursor, _ = error_point(index, 0)
    draw.line((cursor, 428, cursor, 544), fill="#526480", width=2)
    for series, color in ((ep, P_COLOR), (eq, Q_COLOR)):
        draw.line([error_point(i, y) for i, y in enumerate(series)], fill=color, width=3)
        x, y = error_point(index, series[index])
        draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=color)
    caption = ("Selected shift minimizes the sum of the two sampled errors."
               if index == selected else "Slide the periodic input across the fixed window.")
    text(draw, (46, 566), caption, 19)
    text(draw, (723, 565), "p-error", 19, P_COLOR)
    text(draw, (806, 565), "q-error", 19, Q_COLOR)
    return image


if __name__ == "__main__":
    weights = [window(x) for x in X]
    ep, eq = errors(P, weights), errors(Q, weights)
    combined = [p + q for p, q in zip(ep, eq)]
    selected = min(range(len(SHIFTS)), key=combined.__getitem__)
    bound = sum(combined) / len(combined)
    sequence = list(range(0, len(SHIFTS), 2)) + [selected]
    frames = [render(i, weights, ep, eq, bound, selected) for i in sequence]
    target = Path(__file__).with_name("guide.gif")
    frames[0].save(target, save_all=True, append_images=frames[1:],
                   duration=[110] * (len(frames) - 1) + [2200], loop=0, optimize=True)
    frames[-1].save(target.with_suffix(".png"))
