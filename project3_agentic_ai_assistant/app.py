from flask import Flask, request, jsonify
from agent import create_agent, run_agent

app = Flask(__name__)
agent = create_agent()

@app.route('/assist', methods=['POST'])
def assist():
    data = request.json
    query = data['query']
    response = run_agent(query, agent)
    return jsonify({'response': response})

if __name__ == "__main__":
    app.run(debug=True)