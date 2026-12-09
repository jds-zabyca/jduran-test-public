from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    x_demo_texto = fields.Char(string="Texto demo")
