from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    req = request.get_json(silent=True, force=True)
    city = req.get('queryResult', {}).get('parameters', {}).get('geo-city')
    date_time = req.get('queryResult', {}).get('parameters', {}).get('date-time')

    # For now, just reply with the data we got — later we'll add NASA API
    return jsonify({
        "fulfillmentText": f"You are in {city} at {date_time}. I will check the sky for you soon!"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
