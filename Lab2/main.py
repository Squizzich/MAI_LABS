from ast import literal_eval

from validation_user_input import (
    read_int,
    read_float,
    read_color,
    read_filename,
    read_line_style,
    read_points
)

def print_menu():
    menu_buttons = [
        '=== ГЕНЕРАТОР SVG ===\n'
        '1. Квадрат по центру и стороне\n'
        '2. Вложенные квадраты\n'
        '3. Отрезок по двум точкам\n'
        '4. Круг с радиальным градиентом\n'
        '0. Выход\n'
        '========================'
    ]
    return menu_buttons

def valid_user_input_menu():
    choice = read_int("Выберите пункт меню: ", 0, 4)
    return choice


def draw_square(cx, cy, side, fill_color="none",
                stroke_color="", stroke_width=1):

    x = cx - side / 2
    y = cy - side / 2

    element = (
        f'<rect x="{x:g}" y="{y:g}" '
        f'width="{side:g}" height="{side:g}" '
        f'fill="{fill_color}" '
        f'stroke="#{stroke_color}" '
        f'stroke-width="{stroke_width:g}" />'
    )

    return element


def save_svg(filename, width, height, elements):

    svg_content = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
    )
    for element in elements:
        svg_content += "    " + element + "\n"

    svg_content += "</svg>"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(svg_content)

    print(f"Сохранено: {filename}")
    print()

def square_center_side():
    print("\n--- Квадрат по центру и стороне ---")

    width = read_int("Ширина холста: ")
    height = read_int("Высота холста: ")

    cx = read_float("Центр cx: ", positive=False)
    cy = read_float("Центр cy: ", positive=False)
    side = read_float("Сторона квадрата: ")
    color_stroke = read_color("Цвет контура (#RRGGBB): ")
    color_fill = read_color(
        "Цвет заливки (none или #RRGGBB): ",
        allow_none=True
    )

    stroke_width = read_float("Толщина контура: ")
    filename = read_filename()

    elements = draw_square(
        cx, cy, side,
        color_stroke,
        color_fill,
        stroke_width
    )

    save_svg(filename, width, height, elements)

def nested_squares():

    print("\n--- Вложенные квадраты ---")

    width = read_int("Ширина холста: ")
    height = read_int("Высота холста: ")

    cx = read_float("Центр cx: ", positive=False)
    cy = read_float("Центр cy: ", positive=False)

    side = read_float("Сторона внешнего квадрата: ")

    N = read_int("Количество квадратов: ")

    d = read_float("Шаг вложенности: ")

    color_start = read_color("Начальный цвет (#RRGGBB): ")
    color_end = read_color("Конечный цвет (#RRGGBB): ")

    stroke_width = read_float("Толщина контура: ")

    filename = read_filename()

    elements = draw_nested_squares(
        cx, cy, side, d, N,
        color_start, color_end, stroke_width
    )

    save_svg(filename, width, height, elements)

def draw_nested_squares(cx, cy, side, d, N,
                        color_start, color_end, stroke_width):
    elements = []
    for i in range(N):
        side_i = side - 2 * i * d

        if side_i <= 0:
            break
        if N > 1:
            t = i / (N - 1)
        else:
            t = 0

        color_i = interpolate(color_start, color_end, t)
        element = draw_square(
            cx, cy, side_i, fill_color= "none", stroke_color=color_i, stroke_width=stroke_width
        )
        elements.append(element)


    return elements

def interpolate(color_start, color_end, t):
    r1 = int(color_start[1:3], 16)
    g1 = int(color_start[3:5], 16)
    b1 = int(color_start[5:7], 16)

    r2 = int(color_end[1:3], 16)
    g2 = int(color_end[3:5], 16)
    b2 = int(color_end[5:7], 16)

    r = round(r1 + (r2 - r1) * t)
    g = round(g1 + (g2 - g1) * t)
    b = round(b1 + (b2 - b1) * t)

    color = f"{r:02X}{g:02X}{b:02X}"
    return color

def get_line_style(style):
    line_styles = {
        "solid": "",
        "dashed": 'stroke-dasharray="12 6"',
        "dotted": 'stroke-dasharray="1 7" stroke-linecap="round"'
    }

    return line_styles[style]

def draw_line(x1, y1, x2, y2, color_line, stroke_width, stroke_dasharray):
    line_style = get_line_style(stroke_dasharray)
    element = (f'<line x1="{x1:g}" y1="{y1:g}" '
               f'x2="{x2:g}" y2="{y2:g}" '
               f'stroke="{color_line}" '
               f'stroke-width="{stroke_width}" '
               f'{line_style} />')
    return element

def task_line():
    print("\n--- Отрезок по двум точкам ---")
    width = read_int("Ширина изображения: ")
    height = read_int("Высота изображения: ")

    x1 = read_float("Координата x1: ", positive=False)
    y1 = read_float("Координата y1: ", positive=False)
    x2 = read_float("Координата x2: ", positive=False)
    y2 = read_float("Координата y2: ", positive=False)

    color = read_color("Цвет линии (#RRGGBB): ")
    stroke_width = read_float("Толщина линии: ")
    style = read_line_style()
    filename = read_filename()

    element = draw_line(
        x1, y1, x2, y2,
        color, stroke_width, style
    )

    save_svg(filename, width, height, [element])

def draw_polyline(points, color, stroke_width, style):
    line_style = get_line_style(style)

    points_str = " ".join(f"{x:g} {y:g}" for x, y in points)
    element = (
        f'<polygon points="{points_str}" '
        f'fill="none" '
        f'stroke="{color}" '
        f'stroke-width="{stroke_width}" '
        f'{line_style} />'
    )
    return element

def polyline():
    print("--- Ломаная линия по набору точек ---")

    width = read_int("Ширина холста: ")
    height = read_int("Высота холста: ")

    points = read_points()
    if points is None:
        return

    color = read_color("Цвет линии (#RRGGBB): ")
    stroke_width = read_int("Толщина линии: ")

    style = read_line_style()
    filename = read_filename()

    element = draw_polyline(
        points, color, stroke_width, style
    )
    save_svg(filename, width, height, [element])


def draw_gradient_circle(cx, cy, radius, color_start, color_end):

    element = f"""
    <defs>
        <radialGradient id="circleGradient"
                        cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="{color_start}" />
            <stop offset="100%" stop-color="{color_end}" />
        </radialGradient>
    </defs>

    <circle cx="{cx:g}" cy="{cy:g}" r="{radius:g}"
            fill="url(#circleGradient)" />
    """

    return element



def gradient_circle():

    print("\n--- Круг с радиальным градиентом ---")

    width = read_int("Ширина изображения: ")
    height = read_int("Высота изображения: ")

    cx = read_float("Координата центра cx: ", positive=False)
    cy = read_float("Координата центра cy: ", positive=False)

    radius = read_float("Радиус круга: ")

    color_start = read_color("Цвет в центре (#RRGGBB): ")
    color_end = read_color("Цвет на краю (#RRGGBB): ")

    filename = read_filename()

    element = draw_gradient_circle(
        cx, cy, radius,
        color_start, color_end
    )

    save_svg(filename, width, height, [element])


def main():
    while True:
        print(*print_menu())
        choice = valid_user_input_menu()

        if choice == 0:
            print("Выход.")
            break

        elif choice == 1:
            square_center_side()

        elif choice == 2:
            nested_squares()

        elif choice == 3:
            print("Какую линию хотите нарисовать?")
            print("1. Прямая")
            print("2. Ломаная")
            user_input = read_int("Выберите вариант: ")
            if user_input == 1:
                task_line()
            elif user_input == 2:
                polyline()

        elif choice == 4:
            gradient_circle()


if __name__ == "__main__":
    main()