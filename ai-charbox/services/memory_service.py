chat_history=[]

def save_message(user_msg, bot_msg):
    chat_history.append({
        "user": user_msg,
        "bot":bot_msg
    })

def get_history():
    return chat_history