# models/equipo.py
from odoo import fields, models

class Marca(models.Model):
    _name = 'equipo.marcas'
    _descripcion = 'Marca del equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    descripcion = fields.Text(string='Descripción')
    