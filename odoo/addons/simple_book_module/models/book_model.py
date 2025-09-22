from odoo import models, fields

class Book(models.Model):
    _name = 'simple.book'
    _description = 'Simple Book'

    name = fields.Char(string='Book Name', required=True)
    author = fields.Char(string='Author')
    pages = fields.Integer(string='Pages')
