from vkbottle import Text, Callback, Keyboard, KeyboardButtonColor

def get_keyboard():
    keyboard = Keyboard(one_time=False, inline=False)
    keyboard.add(Text('📋 Правила сообщества', payload={'action': 'rules'}))

    keyboard.add(Text('🛡 Модерация', payload={'action': 'moderation'}))

    keyboard.add(Text('📊 Статистика', payload={'action': 'statistic'}))

    keyboard.add(Text('ℹ️ Помощь', payload={'action': 'help'}))

    return keyboard 


def moderation_kb():
    keyboard = Keyboard(one_time=False, inline=False)

    keyboard.add(Text('Список запрещённых слов', payload={'action': 'bad_words'}))
    keyboard.add(Text('Проверить сообщение', payload={'action' : 'check_rules'}))
    keyboard.add(Text('Назад', payload={'action': 'back'}))
    
    return keyboard

def back_keyboard():
    keyboard = Keyboard(one_time=False, inline=False)
    keyboard.add(Callback('Назад', payload={'action': 'back'}))
    return keyboard