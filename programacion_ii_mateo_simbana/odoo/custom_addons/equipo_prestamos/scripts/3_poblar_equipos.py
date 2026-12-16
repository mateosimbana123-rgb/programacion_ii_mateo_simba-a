#-*- coding:utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
EQUIPOS = [
    {'codigo': 'EQ-0101', 'name': 'LaptopDell Latitude 5440', 'categoria': 'laptop', 'marca_id': 1},
    {'codigo': 'EQ-0102', 'name': 'Laptop Hp Probook 450', 'categoria': 'laptop', 'marca_id': 1},
    {'codigo': 'EQ-0103', 'name': 'Proyecto Epson EB-x51', 'categoria': 'proyector', 'marca_id': 1},
    {'codigo': 'EQ-0104', 'name': 'Camara Canon EQ07', 'categoria': 'camara', 'marca_id': 1},
    {'codigo': 'EQ-0105', 'name': 'Tripode Manfrotto', 'categoria': 'otro', 'marca_id': 1},
]
creados = 0

for equipo in EQUIPOS:
    if Equipo.search_count([('codigo', '=', equipo['codigo'])]):
        print(f"{equipo['codigo']} ya existe, se omite")
        continue

    Equipo.create(equipo)
    creados += 1
    print(f"{equipo['codigo']} creado")

env.cr.commit()
total = Equipo.search_count([])
print(f"\n{creados} equipos nuevos. Total en la base de datos {total}")