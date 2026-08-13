from flask import Flask, jsonify, request

app = Flask(__name__)

todos = [{"id": 1, "task": "Learn Flask", "completed": False},
         {"id": 2, "task": "Learn Flask", "completed": False}]

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to the Flask API!"})
    
if __name__ == '__main__':
    app.run(debug=True)