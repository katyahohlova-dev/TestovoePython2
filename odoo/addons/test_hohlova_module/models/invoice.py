from odoo import fields, models, api 

class Invoice(models.Model):
    _name = 'test.hohlova.invoice'
    _description = 'Test Hohlova Invoice'

    name = fields.Char(string='Invoice Name', readonly=True, default=lambda self: self.env['ir.sequence'].next_by_code('test.hohlova.invoice') or 'New') #посмотреть как создается счетчик в odoo
    
    company_id = fields.Many2one('res.company', string='Company', required=True, default=lambda self: self.env.company)
    summ_document = fields.Float(string='Total Summ', compute='_compute_document_summ', store=True)
    stockroom_warehouse = fields.Char(string='Stockroom Warehouse', required=True)
    date = fields.Date(string = 'Date', required=True, default=fields.Date.today)

    specification_ids = fields.One2many('test.hohlova.specification', 'invoice_id', string ='Specifications')

    @api.depends('specification_ids.sum')
    def _compute_document_summ(self):
        for invoice in self:
            invoice.summ_document = sum(spec.sum for spec in invoice.specification_ids)