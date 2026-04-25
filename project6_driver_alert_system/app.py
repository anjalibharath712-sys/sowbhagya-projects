from flask import Flask, request, jsonify
from detect import detect_alert

app = Flask(__name__)

@app.route('/detect', methods=['POST'])
def detect():
    # Assume image upload
    file = request.files['image']
    file.save('temp.jpg')
    result = detect_alert('temp.jpg')
    return jsonify({'status': result})

if __name__ == "__main__":
    app.run(debug=True)