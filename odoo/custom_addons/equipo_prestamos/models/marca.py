# models/equipo.py
from odoo import fields, models

class Marca(models.Model):
    _name = 'equipo.marcas'
    _description = 'Marca del equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    description = fields.Text(string='Descripción')
    