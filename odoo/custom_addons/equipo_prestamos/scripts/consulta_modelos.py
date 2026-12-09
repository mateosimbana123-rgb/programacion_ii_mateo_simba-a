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
#Recorrer modelos
for prestamo in env ['equipo.prestamos.prestamo'].browse(self.ids): 
...    print('prestamo equipo: ' + prestamo.equipo_id.name)


Equipo=env['equipo.prestamos.equipo']
equipos=Equipo.search([])

for equipo in equipos:
...    print("Nombre del equipo: "+equipo.name)
...    if (equipo.marca_id):
....        print("marca: "+equipo.marca_id.name)

env.user.name