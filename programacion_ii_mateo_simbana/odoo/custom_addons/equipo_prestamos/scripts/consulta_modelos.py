#Instancia de modelo
Etiqueta=env['equipo.prestamos.etiqueta']
#Recuperar datos de la base de datos
etiquetas=Etiqueta.search([])
#Imprimir ids
etiquetas.ids
#Lista de un campo especifico
etiquetas.mapped('name')
#tamaño de un arreglo de modelos
len(etiquetas)
#Filtar datos de base de datos
equipos.filtered(lambda e: e.estado == 'disponible')
#Borrar cache de shell
env.cr.rollback()
env.invalidate_all() #luego volver a ejecutar para consultar la base de datos
#Teoria de conjuntos
a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
a | b #Unión
a & b #Intersección
a - b #Diferencia
#Recorrer modelos
for prestamo in env ['equipo.prestamos.prestamo'].browse(self.ids): 
...    print('prestamo equipo: ' + prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.equipo']
equipos=Equipo.search([])

for equipo in equipos:
...    print("Nombre del equipo: "+equipo.name)
...    if (equipo.marca_id):
....        print("marca: "+equipo.marca_id.name)

#Contexto de usuario
env.user.name

#Consulta de grupos de Usuarios
env.ref('base.group_user')

#Consulta de contexto
env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}

env['equipo.prestamos.prestamo'].sudo().search_count([])

prestamo= env['equipo.prestamos.prestamo']

#Consultas
Equipo.search([('estado','=','disponible')])
Equipo.search([('estado','=','disponible'), ('name','=','nueva laptop')])

for equipo in equipos:
...     print("Equipo nombre", equipo.name)
...     print("Equipo codigo", equipo.codigo)
... 
Equipo nombre SILLA EJECUTIVA
Equipo codigo SILLA1
Equipo nombre NUEVA LAPTOP
Equipo codigo abc1
Equipo nombre MONITOR LG 32 PULGADAS
Equipo codigo LG01
Equipo nombre MONITOR 24º
Equipo codigo MON24

>>> for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
...     print("nombre equipo : ", equipo.name)
... 
nombre equipo :  SILLA EJECUTIVA
nombre equipo :  NUEVA LAPTOP
nombre equipo :  MONITOR LG 32 PULGADAS
nombre equipo :  MONITOR 24º

Equipo.count([])
Equipo.search_count([('estado','=','disponible')])

#Dominios de rango
Equipo.search([('estado','=','disponible')])
Equipo.search([('estado','!=','disponible')])
Equipo.search([('estado','=','disponible')])
equipo.prestamos.equipo(2, 3, 4, 5, 6, 7)  

cantidad_equipos_disponibles = Equipo.search_count([('estado', '=', 'disponible')])
>>> print("cantidad de equipos disponibles:" , cantidad_equipos_disponibles)
cantidad de equipos disponibles: 6
>>> cantidad_equipos_mantenimiento = Equipo.search_count([('estado', '=', 'mantenimiento')])
>>> print("cantidad de equipos en mantenimiento:" , cantidad_equipos_mantenimiento)
cantidad de equipos en mantenimiento: 1
>>> Equipo.search([('estado','!=','disponible')])
equipo.prestamos.equipo(1,)
>>> equipos=Equipo.search([('estado','!=','disponible')])
>>> equipos
equipo.prestamos.equipo(1,)
>>> Equipo.search([('estado','in', ['disponible', 'mantenimiento'])])
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)
>>> equipos=Equipo.search([('estado','in', ['disponible', 'mantenimiento'])])
>>> equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)
>>> equipos=Equipo.search_count([('estado','in', ['disponible', 'mantenimiento'])])
>>> equipos
7
>>> equipos=Equipo.search_count([('name', 'like', 'MONI')])
>>> equipos
2
>>> equipos=Equipo.search_count([('name', 'not ilike', 'MONI')])
>>> equipos
5

equipos=Equipo.search_count([('id', '>=', 3)])

equipos=Equipo.search_count([('id', '>', 3)])

equipos=Equipo.search_count([('id', '<=', 3)])

equipos=Equipo.search_count([('id', '<', 3)])

equipos=Equipo.search_count(['|', ('id', '<', 3)])


Equipo.search([('estado','=','disponible'), ('categoria','=','proyector')])

equipos=Equipo.search([('estado','=','disponible'), ('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos=Equipo.search([('estado','=','disponible'),('estado','=','disponible'), ('categoria','=','proyector')])

filtro = []

def dominio_equipos(self, categoria=None, solo_disponibles= False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', 'proyector'))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)


Etiqueta=env['equipo.prestamos.etiqueta']
Etiqueta.create([
...     {
...         'name': 'Equipo de oficina',
...         'codigo': 'eq011',
...         'description': 'description equipos de oficina',
...     },
...     {
...         'name': 'Mesas de oficina',
...         'codigo': 'mesas',
...         'description': 'mesas para la UTE',
...     },
... ])
env.cr.commit()
equipo=Equipo.browse(1)
>>> equipo.write({'name':'laptop abc'})
True
>>> env.cr.commit()
Equipo.search([('categoria', '=', 'otro')]).write({'estado': 'mantenimiento'})
True
>>> env.cr.commit()
Etiqueta.create({
    'name': 'Monitor SAMSUNG 55 PULGADAS',
    'codigo': 'mon021',
    'categoria': 'otro',
    'prestamo_ids':[
        Command.create({'solicitante_id':1, 'fecha_prestamo':'2026-12-01'}),
        Command.create({'solicitante_id':2, 'fecha_prestamo':'2026-12-12'}),
    ]})
    
Equipo.search_read([('estado', '=', 'disponible')], ['name', 'codigo', 'categoria'])

env['equipo.prestamos.prestamo']._read_group(domain=[],groupby=['estado'], aggregates=['id:count'],)
env['equipo.prestamos.prestamo']._read_group(domain=[],groupby=['estado'], aggregates=['id:count_distinct'],)

env['equipo.prestamos.prestamo']._read_group(domain=[('estado','!=','devuelto')],groupby=['solicitante_id','fecha_prestamo:month'])

Prestamo._read_group(domain=[], groupby=['estado'], aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[], groupby=['estado'], aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[], groupby=['estado'], aggregates=['dias_atraso:min', 'dias_atraso:max'])