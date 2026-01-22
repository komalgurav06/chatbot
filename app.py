from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

intents = {
    "greeting": ["hi", "hello", "hiii"],
    "doctor": ["doctor", "doctor available"],
    "appointment": ["appointment", "book appointment"],
    "emergency": ["emergency", "ambulance", "urgent"],
    "opd": ["opd", "opd timing"],
    "location": ["location", "address"],
    "fallback": []
}

responses = {
    "greeting": {
        "text": "Hello! I am MEDI-HELP 🏥. How can I assist you?",
        "quick_replies": ["Doctor", "Appointment", "Emergency", "OPD Timing"]
    },
    "doctor": {
        "text": "Doctors are available from 9 AM to 1 PM & 5 PM to 8 PM.",
        "quick_replies": ["Appointment", "Emergency", "OPD Timing"]
    },
    "appointment": {
        "text": "Appointments can be booked at the reception or by phone.",
        "quick_replies": ["Emergency", "Appointment", "OPD Timing"]
    },
    "emergency": {
        "text": "Emergency service available 24x7. Ambulance: 108 🚑",
        "quick_replies": ["Emergency", "Appointment"]
    },
    "opd": {
        "text": "OPD timing: Monday to Saturday, 9 AM – 1 PM.",
        "quick_replies": ["Doctor", "Emergency", "Appointment"]
    },
    "location": {
        "text": "City Hospital, Ring Road, Surat.",
        "quick_replies": ["Emergency", "Appointment", "OPD Timing"]
    },
    "fallback": {
        "text": "Sorry, I didn't understand. Please choose an option below.",
        "quick_replies": ["Doctor", "Appointment", "Emergency"]
    }
}


def get_intent(message):
    message_lower = message.lower()

    for intent, keywords in intents.items():
        if any(keyword in message_lower for keyword in keywords):
            return intent
    return 'fallback'    

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/style.css')
def style():
    return send_file('style.css')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message','')
    intent = get_intent(user_message)
    response = responses[intent] 
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)