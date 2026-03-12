from flask import Flask, render_template, request, redirect
# from flask_sqlalchemy import SQLAlchemy

# Create Flask App instance
app = Flask(__name__)

# Create Home Route
@app.route('/')
def index():
   return "Hello world"

# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)