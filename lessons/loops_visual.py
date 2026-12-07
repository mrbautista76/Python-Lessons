"""Visual lesson: for loops, while loops, and the loop-and-a-half.

Run:  python lessons/loops_visual.py
Each demo draws on screen with turtle so you can SEE every pass through the loop.
"""
import turtle

SPEED = 3  # 1 = slow, 10 = fast; slow is easier to follow


def make_pen(color):
    pen = turtle.Turtle()
    pen.speed(SPEED)
    pen.color(color)
    pen.pensize(3)
    return pen


def label(text):
    """Show a short message on the screen."""
    writer = turtle.Turtle(visible=False)
    writer.penup()
    writer.goto(-280, 250)
    writer.write(text, font=("Arial", 16, "bold"))


def demo_for_loop(screen):
    """FOR loop: we know HOW MANY times to repeat (4 sides of a square)."""
    screen.clear()
    label("FOR loop: repeat exactly 4 times -> square")
    pen = make_pen("blue")
    for side in range(4):
        print("for loop: side number", side + 1)
        pen.forward(100)
        pen.left(90)


def demo_while_loop(screen):
    """WHILE loop: repeat UNTIL a condition becomes False (spiral grows)."""
    screen.clear()
    label("WHILE loop: keep going while length < 150")
    pen = make_pen("green")
    length = 10
    while length < 150:
        print("while loop: length is", length)
        pen.forward(length)
        pen.left(90)
        length = length + 10  # change the variable or the loop never ends!


def demo_loop_and_a_half(screen):
    """Loop and a half: loop forever, read input, break in the middle."""
    screen.clear()
    label("Loop and a half: draw circles until you type 'stop'")
    pen = make_pen("red")
    radius = 20
    while True:
        answer = screen.textinput("Loop and a half", "Type 'stop' to quit, or press OK to draw a circle:")
        if answer is None or answer.strip().lower() == "stop":
            break  # the "half": exit in the middle of the loop
        pen.circle(radius)
        radius += 15


def main():
    screen = turtle.Screen()
    screen.setup(700, 600)
    for demo in (demo_for_loop, demo_while_loop, demo_loop_and_a_half):
        demo(screen)
        screen.textinput("Next", "Press OK to continue")
    screen.bye()


if __name__ == "__main__":
    main()
