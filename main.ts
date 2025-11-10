input.onButtonPressed(Button.A, function on_button_pressed_a() {
    basic.showIcon(IconNames.SmallSquare)
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    basic.showIcon(IconNames.Square)
})
input.onButtonPressed(Button.AB, function on_button_pressed_ab() {
    basic.showIcon(IconNames.Scissors)
})
input.onGesture(Gesture.Shake, function movimiento() {
    basic.showIcon(helpers.arrayPickRandom([IconNames.Scissors, IconNames.Square, IconNames.SmallSquare]))
})
