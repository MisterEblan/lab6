from collections.abc import Callable
from lab1_functions import f
import tkinter as tk

CANVAS_WIDTH = 1000
CANVAS_HEIGHT = 900

x_min, x_max = -10, 10
y_min, y_max = -1.5, 1.5

root = tk.Tk()
canvas = tk.Canvas(
    root,
    width=CANVAS_WIDTH,
    height=CANVAS_HEIGHT,
    bg="white"
)
canvas.pack()

def to_px(x: float, y: float) -> tuple[float, float]:
    """Преобразование координат в пиксели

    Args:
        x: координата по оси $Ox$.
        y: координата по оси $Oy$.

    Returns:
        координаты в пикселях
    """
    px = (x - x_min) / (x_max - x_min) * CANVAS_WIDTH
    py = CANVAS_HEIGHT - (y - y_min) / (y_max - y_min) * CANVAS_HEIGHT
    return px, py

def draw_axes(
    canvas: tk.Canvas
) -> None:
    """Рисует оси

    Args:
        canvas: холст, на котором будут рисоваться оси.

    Returns:
        только рисует, мутируя холст.
    """
    x0, y0 = to_px(0, 0)
    canvas.create_line(0, y0, CANVAS_WIDTH, y0, fill="black")  # x-axis
    canvas.create_line(x0, 0, x0, CANVAS_HEIGHT, fill="black")  # y-axis

def draw_graph(
    f: Callable[[float], float],
    canvas: tk.Canvas,
    step: float = (x_max - x_min) / 1000
) -> None:
    """Рисует график функции f

    Args:
        f: функция, график которой рисуется.
        canvas: холст, где рисуется график.
        step: шаг точек на графике. Чем меньше, тем плавнее.

    Returns:
        только рисует, мутируя холст.
    """
    x = x_min
    while x < x_max:
        try:
            x_next = x + step
            y = f(x)
            y_next = f(x_next)

            px1, py1 = to_px(x, y)
            px2, py2 = to_px(x_next, y_next)

            canvas.create_line(px1, py1, px2, py2, fill="blue")
            x = x_next
        except ZeroDivisionError:
            x = x + step
            continue

def main():
    draw_axes(canvas)
    draw_graph(f, canvas)

    root.mainloop()

if __name__ == "__main__":
    main()
