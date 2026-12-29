from vkbottle import Callback, Keyboard, KeyboardButtonColor

def get_keyboard():
    keyboard = Keyboard(one_time=False, inline=False)
    keyboard.add(Callback('📋 Правила сообщества', payload={'action': 'rules'}))

    keyboard.add(Callback('🛡 Модерация', payload={'action': 'moderation'}))

    keyboard.add(Callback('📊 Статистика', payload={'action': 'statistic'}))

    keyboard.add(Callback('ℹ️ Помощь', payload={'action': 'help'}))

    return keyboard 


def moderation_kb():
    keyboard = Keyboard(one_time=False, inline=False)

    keyboard.add(Callback('Список запрещённых слов', payload={'action': 'bad_words'}))
    keyboard.add(Callback('Проверить сообщение', payload={'action' : 'check_rules'}))
    keyboard.add(Callback('Назад', payload={'action': 'back'}))
    
    return keyboard

def back_keyboard():
    keyboard = Keyboard(one_time=False, inline=False)
    keyboard.add(Callback('Назад', payload={'action': 'back'}))
    return keyboard