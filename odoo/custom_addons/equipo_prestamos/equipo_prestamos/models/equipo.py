# models/equipo.py
from odoo import fields, models

class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _descripcion = 'Equipo disponible para préstamo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de inventario')
    categoria = fields.Selection([
        ('laptop', 'Laptop'),
        ('impresora', 'Impresora'),
        ('proyector', 'Proyector'),
        ('camara', 'Cámara'),
        ('otro', 'Otro'),
    ], string='Categoría')
    marca_id = fields.Many2one(
        comodel_name='equipo.prestamos.marca',
        string='Marca',
        required=True,
        ondelete='restrict',
        index=True,
    )
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')

    prestamo_ids = fields.One2many(
        comodel_name='equipo.prestamos.prestamo',
        inverse_name='equipo_id',
        string='Historial de préstamos',
    )
    etiqueta_ids = fields.Many2many(
        comodel_name='equipo.prestamos.etiqueta',
        relation='equipo_prestamos_equipo_etiqueta_rel',
        column1='equipo_id',
        column2='etiqueta_id',
        string='Etiquetas',
    )