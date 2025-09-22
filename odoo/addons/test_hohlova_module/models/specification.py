from odoo import fields, models, api 

class Specification(models.Model):
    _name = 'test.hohlova.specification'
    _description = 'Test Hohlova Specification'

    product_id = fields.Many2one('product.product', string='Product')
    quantity = fields.Float(required=True, string='Quantity')
    price = fields.Float(required=True, string='Price')
    sum = fields.Float(string='Sum', compute = '_compute_sum')
    invoice_id = fields.Many2one('test.hohlova.invoice', string='Invoice')

    @api.depends('price', 'quantity')
    def _compute_sum(self):
        for specification in self:
            specification.sum = specification.price * specification.quantity