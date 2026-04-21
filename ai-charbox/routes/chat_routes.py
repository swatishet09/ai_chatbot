from flask import Blueprint, request,jsonify
from services.chatbot_service import get_response
from services.memory_service import save_message, get_history

# Create a Blueprint
chat_bp=Blueprint('chat', __name__)



@chat_bp.route('/chat',methods=['POST'])
def chat():
    user_messaage=request.json.get("message")

    bot_response=get_response(user_messaage)

    save_message(user_messaage,bot_response)

    return jsonify({
        "response" : bot_response
    })


@chat_bp.route('/history', methods=['GET'])
def history():
    return jsonify(get_history())

 