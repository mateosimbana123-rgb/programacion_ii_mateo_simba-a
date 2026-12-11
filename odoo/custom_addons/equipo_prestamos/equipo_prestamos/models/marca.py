from odoo import fields, models


class Marca(models.Model):
<<<<<<< HEAD
    _name = 'equipo.marcas'
    _descripcion = 'Marca del equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    descripcion = fields.Text(string='Descripción')
    
=======
    _name = 'equipo.prestamos.marca'
    _description = 'Marca del equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    description = fields.Text(string='Descripción')
>>>>>>> 937f7bb7e493dfd5b1271e54dcf1bf19ccbda93c
