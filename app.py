import os
from google import genai
from flask import Flask, request, jsonify, render_template

# إعداد الـ Client الجديد
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.json
        user_message = data.get("message", "")

        # طريقة الاستدعاء الجديدة للموديل
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message,
        )
        bot_reply = response.text

        print(f"User: {user_message} | AI: {bot_reply[:50]}...")

        return jsonify({
            "status": "success",
            "data": {"bot_reply": bot_reply}
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)
