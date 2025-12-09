# app.py
from flask import Flask
from views.web_view import app   # Flask app


if __name__ == "__main__":     
    app.run(debug=True) 
