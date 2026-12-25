from vkbottle import Keyboard, KeyboardButtonColor, Text

def get_keyboard():
    keyboard = Keyboard()
    row = 0
    GENRES = ['Ужастики','Драма', 'Комедия', 'Мультфильмы']

    for i in GENRES:
        keyboard.add(Text(i, payload={'category':i}))
        row += 1

        if row == 2:
            row = 0
            keyboard.row()

    return keyboard.get_json()