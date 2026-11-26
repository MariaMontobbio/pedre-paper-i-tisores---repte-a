user_hand = 0
hand = 0

def piedra():
    global user_hand
    user_hand = 1
    basic.show_icon(IconNames.SMALL_SQUARE)

def tijeras():
    global user_hand
    user_hand = 3
    basic.show_icon(IconNames.SCISSORS)

def papel():
    global user_hand
    user_hand = 2
    basic.show_icon(IconNames.SQUARE)

input.on_button_pressed(Button.AB, tijeras)
input.on_button_pressed(Button.B, papel)
input.on_button_pressed(Button.A, piedra)

def on_gesture_shake():
    global hand
    global user_hand

    hand = randint(1, 3)

    """
    1->piedra
    2-> papel
    3-> tijeras
    """

    if (hand == 1 and user_hand == 2) or (hand == 2 and user_hand == 3) or (hand == 3 and user_hand == 1): #gana
        basic.show_icon(IconNames.HAPPY)
    elif (hand == 1 and user_hand == 3) or (hand == 2 and user_hand == 1) or (hand == 3 and user_hand == 2): #pierde
        basic.show_icon(IconNames.SAD)
    else:
        basic.show_icon(IconNames.ASLEEP) #empate

input.on_gesture(Gesture.SHAKE, on_gesture_shake)


