from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# Root directory path
root_dir = os.path.dirname(os.path.abspath(__file__))

# Route for homepage
@app.route('/')
def home():
    return send_from_directory(root_dir, 'index.html')

# Run the application
if __name__ == '__main__':
    app.run()