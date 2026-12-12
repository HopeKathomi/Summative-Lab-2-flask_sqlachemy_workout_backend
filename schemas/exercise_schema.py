from marshmallow import Schema, fields, validate

class ExerciseSchema(Schema):
    id = fields.Integer(dump_only = True)
    name = fields.String(validate = validate.Length(min=3))
    category = fields.String(validate = validate.Length(min=3))
    equipment_needed = fields.String(validate = validate.Length(min=3))