from flask import Flask, jsonify
from flask_migrate import Migrate
from db_connection import db
from schemas.workout_schema import WorkoutSchema
from models.workout import Workout
from marshmallow import ValidationError

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout_application_database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)
migrate = Migrate(app, db)
work_out_schema = WorkoutSchema()

@app.route("/")
def home():
    data = {
    "reps" : -1
    }
    try:
        data = work_out_schema.load(data)
        print(data)
    except ValidationError as error:
        print("Validation error:", error.messages)
    return jsonify({"data":data})
    

if __name__ == '__main__':
    app.run(debug=True)