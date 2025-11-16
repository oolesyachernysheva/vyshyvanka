import turtle
import random

# Традиционные цвета вышиванки
UKRAINIAN_COLORS = {
    "red": "#C8102E",      # Червоний
    "black": "#000000",    # Чорний
    "yellow": "#FFD700",   # Жовтий
    "white": "#FFFFFF",    # Білий
    "blue": "#0057B7"      # Синій
}

# Прості мотиви
PATTERNS = [
    lambda t: draw_rhombus(t),
    lambda t: draw_cross(t),
    lambda t: draw_star(t),
    lambda t: draw_wave(t)
]

def draw_rhombus(t, size=10):
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(60)
        t.forward(size)
        t.left(120)
    t.end_fill()

def draw_cross(t, size=10):
    t.width(3)
    t.forward(size)
    t.backward(size//2)
    t.left(90)
    t.forward(size)
    t.backward(size//2)
    t.right(90)
    t.backward(size//2)
    t.width(1)

def draw_star(t, size=10):
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

def draw_wave(t, size=10):
    for _ in range(3):
        t.circle(size, 90)
        t.circle(-size, 90)

def draw_pattern_row(t, width, cell_size, colors):
    for _ in range(width // cell_size):
        pattern = random.choice(PATTERNS)
        color = random.choice(colors)
        t.color(color)
        pattern(t)
        t.penup()
        t.forward(cell_size)
        t.pendown()

def generate_vyshyvanka(width=600, height=400, cell_size=20):
    screen = turtle.Screen()
    screen.setup(width + 50, height + 100)
    screen.bgcolor("#FFF9F0")
    screen.title("Вишиванка — український орнамент")
    
    t = turtle.Turtle()
    t.speed(0)
    t.width(1)
    
    colors = [UKRAINIAN_COLORS["red"], UKRAINIAN_COLORS["black"]]
    border_color = UKRAINIAN_COLORS["black"]
    
    # Верхня рамка
    t.penup()
    t.goto(-width//2, height//2)
    t.pendown()
    t.color(border_color)
    t.width(8)
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(40)
        t.right(90)
    t.width(1)
    
    # Основний орнамент
    t.penup()
    t.goto(-width//2 + cell_size, height//2 - 60)
    t.pendown()
    
    for row in range((height - 100) // cell_size):
        if row % 3 == 1:
            colors = [UKRAINIAN_COLORS["red"], UKRAINIAN_COLORS["yellow"]]
        else:
            colors = [UKRAINIAN_COLORS["black"], UKRAINIAN_COLORS["red"]]
        draw_pattern_row(t, width, cell_size, colors)
        t.penup()
        t.goto(-width//2 + cell_size, t.ycor() - cell_size)
        t.pendown()
    
    # Підпис
    t.penup()
    t.goto(0, -height//2 + 20)
    t.color(UKRAINIAN_COLORS["blue"])
    t.write("З Україною в серці", align="center", font=("Arial", 16, "bold"))
    
    screen.exitonclick()

def main():
    print("Генератор орнаменту вишиванки")
    print("Традиційні кольори та мотиви")
    generate_vyshyvanka()

if __name__ == "__main__":
    main()
