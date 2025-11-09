from collections.abc import Callable
from lab1_functions import f
import tkinter as tk
from tkinter import messagebox

CANVAS_WIDTH = 500
CANVAS_HEIGHT = 500

GRAPH_COLOR = "#FF0000"
PEN_THICKNESS = 4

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

    canvas.create_text(260, 10, text="y")
    canvas.create_text(490, 260, text="x")

    scale = 25
    for i in range(x_min, x_max + 1):
        if i != 0:
            x_pos = 250 + i * scale
            if 0 <= x_pos <= 500:
                canvas.create_line(x_pos, 245, x_pos, 255, width=1, fill='black')
                canvas.create_text(x_pos, 265, text=str(i), fill="purple")

            y_pos = 250 - i * scale
            if 0 <= y_pos <= 500:
                canvas.create_line(245, y_pos, 255, y_pos, width=1, fill='black')
                canvas.create_text(235, y_pos, text=str(i), fill="purple")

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

            canvas.create_line(
                px1,
                py1,
                px2,
                py2,
                fill=GRAPH_COLOR,
                width=PEN_THICKNESS
            )
            x = x_next
        except ZeroDivisionError:
            x = x + step
            continue
    canvas.create_text(
        120,
        75,
        text="y = sin(x) * sqrt( (x+3) / (x-3) )",
        fill=GRAPH_COLOR
    )

def calculate() -> None:
    try:
        x = float(entry.get())

        result = f(x)

        result_window = tk.Toplevel(root)
        result_window.title("Result")
        result_window.geometry("300x100")

        label_result = tk.Label(
            result_window,
            text=f"Result: {result}"
        )
        label_result.pack()

    except ZeroDivisionError as err:
        messagebox.showerror(str(err))

if __name__ == "__main__":
    draw_axes(canvas)
    draw_graph(f, canvas)

    frame = tk.Frame(root)
    frame.pack(pady=10)

    tk.Label(
        frame,
        text="Enter x:"
    ).pack(side="left", padx=5)
    entry = tk.Entry(frame, width=15)
    entry.pack(side="left", padx=5)

    btn = tk.Button(
        frame,
        text="Calculate",
        command=calculate
    )
    btn.pack(side="left", padx=5)

    label = tk.Label(frame, text="Result:")
    label.pack(side="left", padx=5)

    root.mainloop()

