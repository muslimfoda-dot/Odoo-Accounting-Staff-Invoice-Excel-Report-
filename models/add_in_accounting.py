from odoo import api, fields, models


class TaxMemberWizard(models.TransientModel):
    _name = 'tax.member.wizard'
    _description = 'Tax Member Wizard'

    date_from = fields.Date(string="Date From")
    date_to = fields.Date(string="Date To")
    staff_member = fields.Many2one('res.partner', string="Partner")

    def wizard_xlsx_report(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': f'/excel/report?wizard_id={self.id}',
            'target': 'new',
        }

class AddFiled(models.Model):
    _inherit = 'account.move'


    staff_member = fields.Many2one('res.partner', string="Partner")
