from flask import Flask
from dotenv import load_dotenv
from flask_pymongo import PyMongo
import os


load_dotenv()


app=Flask(__name__)

app.config["MONGO_URI"]=os.getenv("MONGO_DB_URI")
app.config["SECRET_KEY"]=os.getenv("SECRET_KEY")


# setup the db

mongodb_client=PyMongo(app)
db=mongodb_client.db



@app.route("/")
def home():
    return "Hello world!"



if __name__== "__main__":
    app.run(debug=True)