from flask import Flask, request, jsonify
from rag_system import setup_rag, query_documents

app = Flask(__name__)
qa_chain = setup_rag()

@app.route('/query', methods=['POST'])
def query():
    data = request.json
    query_text = data['query']
    answer = query_documents(query_text, qa_chain)
    return jsonify({'answer': answer})

if __name__ == "__main__":
    app.run(debug=True)