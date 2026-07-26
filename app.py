from flask import Flask, render_template

app = Flask(__name__)

# Main route to serve our UI
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Start the secure server
    app.run(host='0.0.0.0', port=5000)
