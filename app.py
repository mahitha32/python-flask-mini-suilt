from flask import Flask

# Create Flask application
app = Flask(__name__)

# Welcome route
@app.route('/')
def welcome():
    return "<center><Big> Qs_Flaskapp </big></center< <hr>"

# Run the application
if __name__ == '__main__':
    app.run(debug=True)