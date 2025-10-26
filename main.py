import math

class GeomFigure:

    figures = {}

    def __init__(self):

        (self.figures_in_class())

    def figures_in_class(self):
        self.figures['circle'] = {
            'formula': self.circle_square
        }

        self.figures['triangle'] = {
            'formula': self.triangle_square
        }

    def circle_square(self, radius):
        if radius < 0:
            return "Радиус должен быть больше либо равен 0"

        return math.pi * radius ** 2

    def triangle_square(self, side1, side2, side3):
        if side1 <= 0 or side2 <= 0 or side3 <= 0:
            return "Стороны треугольника должны быть больше 0"

        if (side1 + side2 <= side3 or side1 + side3 <= side2 or side2 + side3 <= side1):
            return "При заданных сторонах, треугольник не существует"

        half_p = (side1 + side2 + side3) / 2
        square = (half_p * (half_p - side1) * (half_p - side2) * (half_p - side3)) ** 0.5

        # Определение прямоугольный треугольник (True) или нет (False)
        is_right = abs(side1 ** 2 + side2 ** 2 - side3 ** 2) < 1e-9 or \
                   abs(side1 ** 2 + side3 ** 2 - side2 ** 2) < 1e-9 or \
                   abs(side2 ** 2 + side3 ** 2 - side1 ** 2) < 1e-9

        return square, is_right

    """Может не совсем поняла задание про добавление фигур, но реализовала таким образом, что в класс
    добавляется новая фигура с ее названием figure_name и с формулой подсчета площади, добавление примерно такое:
        def rectangle_area(side1, side2):
        if side1 <= 0 or side2 <= 0:
            return "Стороны должны быть больше 0"
        return side1 * side2

        success = add_figure(
            figure_name='rectangle',
            square_formula=rectangle_area)
        print(f"Прямоугольник добавлен: {success}")"""
    def add_figure(self, figure_name, square_formula):
        if figure_name in self.figures:
            return False

        self.figures[figure_name] = {
            'formula': square_formula
        }
        return True

    """Добавила также возможность удаление фигуры из класса по ее названию, кроме треугольника и круга"""
    def remove_figure(self, figure_name):
        if figure_name not in self.figures:
            return False

        if figure_name in ['circle', 'triangle']:
            return False

        del self.figures[figure_name]
        return True

calculator = GeomFigure()
def find_circle_area(radius):
    return calculator.circle_square(radius)

def find_triangle_area(side1, side2, side3):
    return calculator.triangle_square(side1, side2, side3)

def add_figure(figure_name, square_formula):
    return calculator.add_figure(figure_name, square_formula)

def remove_figure(figure_name):
    return calculator.remove_figure(figure_name)