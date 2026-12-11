from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo.prestamos.marca'
    _description = 'Marca del equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    description = fields.Text(string='Descripción')