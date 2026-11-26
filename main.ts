let user_hand = 0
let hand = 0
input.onButtonPressed(Button.AB, function tijeras() {
    
    user_hand = 3
    basic.showIcon(IconNames.Scissors)
})
input.onButtonPressed(Button.B, function papel() {
    
    user_hand = 2
    basic.showIcon(IconNames.Square)
})
input.onButtonPressed(Button.A, function piedra() {
    
    user_hand = 1
    basic.showIcon(IconNames.SmallSquare)
})
// empate
input.onGesture(Gesture.Shake, function on_gesture_shake() {
    
    
    hand = randint(1, 3)
    /** 
    1->piedra
    2-> papel
    3-> tijeras
    
 */
    if (hand == 1 && user_hand == 2 || hand == 2 && user_hand == 3 || hand == 3 && user_hand == 1) {
        // gana
        basic.showIcon(IconNames.Happy)
    } else if (hand == 1 && user_hand == 3 || hand == 2 && user_hand == 1 || hand == 3 && user_hand == 2) {
        // pierde
        basic.showIcon(IconNames.Sad)
    } else {
        basic.showIcon(IconNames.Asleep)
    }
    
})
