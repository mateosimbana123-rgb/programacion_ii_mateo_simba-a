from odoo import fields, models


class Mueble(models.Model):
    _name = 'equipo.prestamos.mueble'
    _description = 'Mueble disponible'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de inventario')
    categoria = fields.Selection([
        ('mesa', 'Mesa'),
        ('silla', 'Silla'),
        ('armario', 'Armario'),
        ('otro', 'Otro'),
    ], string='Categoría', default='otro', required=True)
    descripcion = fields.Text(string='Descripción')
    precio = fields.Float(string='Precio', required=True, default=0.0)
    stock = fields.Integer(string='Existencias', required=True, default=0)
