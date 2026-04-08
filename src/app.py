from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    try:
        return 'Hello, World!'
    except Exception as e:
        return f"An error occurred: {e}", 500

if __name__ == '__main__':
    try:
        app.run(debug=True)
    except Exception as e:
        print(f"An error occurred during app execution: {e}")