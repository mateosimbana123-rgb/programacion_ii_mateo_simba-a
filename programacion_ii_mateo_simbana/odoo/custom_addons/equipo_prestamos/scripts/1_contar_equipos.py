#-*- coding:utf-8 -*-

Equipo = env ['equipo.prestamos.equipo']
Prestamo = env ['equipo.prestamos.prestamo']


print('Equipo:', Equipo.search_count([]))
print('Prestamo:', Prestamo.search_count([]))
print('Prestamo activo:', Prestamo.search_count([('estado','=','activo')]))