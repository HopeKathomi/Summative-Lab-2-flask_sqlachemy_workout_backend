from db_connection import db

class Exercise(db.Model):
    __tablename__ = "exercises"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.String, nullable=False)

    workout_exercises = db.relationship("WorkoutExercise", back_populates = "exercise", cascade="all, delete-orphan")