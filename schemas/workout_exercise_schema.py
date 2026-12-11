from marshmallow import Schema, fields, validate

class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id =fields.Integer(load_only=True)
    exercise_id =fields.Integer(load_only=True)
    reps = fields.Integer(validate = validate.Range(min=1))
    sets = fields.Integer(validate = validate.Range(min=1))
    duration_seconds = fields.Integer(validate = validate.Range(min=30))