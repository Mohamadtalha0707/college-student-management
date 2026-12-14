from odoo import models, fields


class CollegeStudent(models.Model):
    _name = "college.student"
    _description = "College Student"

    name = fields.Char(string="Student Name", required=True)
    age = fields.Integer(string="Age")
    email = fields.Char(string="Email")
    admission_date = fields.Date(string="Admission Date")
