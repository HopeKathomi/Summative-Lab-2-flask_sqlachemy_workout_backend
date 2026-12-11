from datetime import date
from app import app
from db_connection import db
from models.workout import Workout
from models.exercise import Exercise
from models.workoutexercises import WorkoutExercise


with app.app_context():


    pushups = Exercise(
        name="Push-ups",
        category="Chest",
        equipment_needed="None"
    )

    squats = Exercise(
        name="Squats",
        category="Legs",
        equipment_needed="None"
    )

    bench_press = Exercise(
        name="Bench Press",
        category="Chest",
        equipment_needed="Barbell"
    )

    db.session.add_all([
        pushups,
        squats,
        bench_press
    ])

    db.session.flush()


    push_day = Workout(
        date=date(2026, 12, 10),
        duration_minutes=45,
        notes="Upper body training"
    )

    full_body = Workout(
        date=date(2026, 12, 11),
        duration_minutes=60,
        notes="Full body training"
    )

    db.session.add_all([
        push_day,
        full_body
    ])

    db.session.flush()


    workout_exercises = [

        WorkoutExercise(
            workout=push_day,
            exercise=pushups,
            sets=3,
            reps=12,
            duration_seconds = 300
        ),

        WorkoutExercise(
            workout=push_day,
            exercise=bench_press,
            sets=4,
            reps=10,
            duration_seconds = 420
        ),

        WorkoutExercise(
            workout=full_body,
            exercise=pushups,
            sets=3,
            reps=15,
            duration_seconds = 480
        ),

        WorkoutExercise(
            workout=full_body,
            exercise=squats,
            sets=3,
            reps=12,
            duration_seconds = 540
        )
    ]

    db.session.add_all(workout_exercises)

    db.session.commit()

    print("Initial data added to database")
