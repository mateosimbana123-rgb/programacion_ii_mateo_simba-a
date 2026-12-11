# models/resguardo.py
from odoo import fields, models


class Resguardo(models.Model):
    _name = 'equipo.prestamos.resguardo'
    _descripcion = 'Resguardo exclusivo de equipo'
    
    name = fields.Char(string='Código de resguardo', required=True)
    responsable = fields.Char(string='Responsable asignado', required=True)
    departamento = fields.Char(string='Departamento / Área')
    fecha_asignacion = fields.Date(
        string='Fecha de asignación',
        default=fields.Date.today,
    )
    observaciones = fields.Text(string='Observaciones')

    equipo_id = fields.Many2one(
        comodel_name='equipo.prestamos.equipo',
        string='Equipo asignado',
        ondelete='restrict',
    )

    _equipo_unico = models.Constraint(
        'UNIQUE(equipo_id)',
        'Este equipo ya tiene un resguardo asignado en una relación uno a uno.',
    )   