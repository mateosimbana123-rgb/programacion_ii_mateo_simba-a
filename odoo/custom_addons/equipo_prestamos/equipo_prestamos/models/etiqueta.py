from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _descripcion = 'Etiqueta para clasificar el equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    descripcion = fields.Text(string='Descripción')

