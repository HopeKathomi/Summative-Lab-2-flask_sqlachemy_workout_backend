from marshmallow import Schema, fields, validate

class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id =fields.Integer(load_only=True)
    exercise_id =fields.Integer(load_only=True)
    reps = fields.Integer(validate = validate.Range(min=1))
