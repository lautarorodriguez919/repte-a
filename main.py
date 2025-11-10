def on_button_pressed_a():
    basic.show_icon(IconNames.SMALL_SQUARE)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_icon(IconNames.SQUARE)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_button_pressed_ab():
    basic.show_icon(IconNames.SCISSORS)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def movimiento():
    basic.show_icon(helpers.array_pick_random([IconNames.SCISSORS,IconNames.SQUARE, IconNames.SMALL_SQUARE]))
input.on_gesture(Gesture.SHAKE, movimiento)

