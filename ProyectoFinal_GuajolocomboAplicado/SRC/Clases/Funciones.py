# Programa: Funciones.py
# Objetivo: Funciones para el programa de vacaciones, como cargar datos, 
# buscar empleados, actualizar vacaciones, etc.
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import date,datetime
import csv
from Clases.Solicitudes import Solicitudes
from Clases.EmpleadoSin import EmpleadoSin
from Clases.EmpleadoConf import EmpleadoConf
from Clases.EmpleadoTemp import EmpleadoTemp

def cargar_catalogo():
    """
    Función para cargar el catálogo de vacaciones desde un archivo CSV
    :return: Lista de listas con el catálogo de vacaciones
    :rtype: list
    """
    catalogo = []
    with open("catalogo.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        for fila in reader:
            catalogo.append(fila)
    return catalogo

def cargar_empleados():
    """
    Función para cargar los empleados desde un archivo CSV
    :return: Diccionario con los empleados
    :rtype: dict
    """
    empleados = {}
    with open("empleados.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        for fila in reader:
            if fila[0] == "Sindicalizado":
                ejen = EmpleadoSin(fila[0], fila[1], fila[2],
                                   fila[3], fila[4], fila[5], fila[6],
                                   fila[7], fila[8], fila[9], fila[10],
                                   fila[11], fila[12], fila[13])
                empleados[str(ejen.num_emp)] = ejen
                continue
            if fila[0] in ["Confianza" , "De Confianza"]:
                ejen = EmpleadoConf(fila[0], fila[1], fila[2],
                                                 fila[3], fila[4], fila[5], fila[6],
                                                 fila[7], fila[8], fila[9], fila[10],
                                                 fila[11], fila[12], fila[13], fila[14])
                empleados[str(ejen.num_emp)] = ejen
                continue
            if fila[0] == "Temporal":
                ejen = EmpleadoTemp(fila[0], fila[1], fila[2],
                                                 fila[3], fila[4], fila[5], fila[6],
                                                 fila[7], fila[8], fila[9], fila[10],
                                                 fila[11], fila[14], fila[12], fila[13], )
                empleados[str(ejen.num_emp)] = ejen
                continue
    return empleados

def crit_busqueda(criterio1: str, criterio2: str):
    """
    Función para pedir los criterios de búsqueda al usuario
    :param criterio1: Primer criterio de búsqueda
    :type criterio1: str
    :param criterio2: Segundo criterio de búsqueda
    :type criterio2: str
    :return: Lista de criterios de búsqueda
    :rtype: list
    """
    criterios = []
    while True:
        print("¿Que desea hacer?")
        print("1. Añadir un elemento a la búsqueda")
        print("2. Buscar")
        opcion = input("Digite su opción: ")
        if opcion not in ["1", "2"]:
            print("No sé qué deseas hacer")
            continue
        if opcion == "2":
            break
        if criterio1 == "la fecha de contratación":
            while True:
                try:
                    valor1 = input(f"Ingrese {criterio1}: ")
                    valor1 = datetime.strptime(valor1, "%d-%m-%Y").date()
                    break
                except ValueError:
                    print("Dato inválido (Formato: dd-mm-aaaa)")
        else:
            valor1 = input(f"Ingrese {criterio1}: ").replace(" ", "").title()
        if criterio2 == "0":
            criterios.append([valor1])
        else:
            valor2 = input(f"Ingrese {criterio2}: ").replace(" ", "").title()
            criterios.append([valor1, valor2])
    return criterios


def busqueda(criterio1, criterio2, lista_criterios: list):
    """
    Función para buscar empleados o solicitudes según los criterios de búsqueda
    :param criterio1: Primer criterio de búsqueda
    :type criterio1: str or datetime.date
    :param criterio2: Segundo criterio de búsqueda
    :type criterio2: str or datetime.date
    :param lista_criterios: Lista de criterios de búsqueda
    :type lista_criterios: list
    :return: True si se encuentra un elemento que coincida con los criterios, False en caso contrario
    :rtype: bool
    """
    if not isinstance(criterio1, date):
        criterio1_1=criterio1.replace(" ", "").title()
    else:
        criterio1_1=criterio1
    criterio2_1 = criterio2.replace(" ", "").title()
    if len(lista_criterios)==0:
        return False
    else:
        for d in lista_criterios:
            if criterio2_1 == "0":
                if criterio1_1 == d[0]:
                    return True
            else:
                if criterio1_1 == d[0] and criterio2_1 == d[1]:
                    return True
    return False

def mensaje(y: list):
    """
    Función para mostrar un mensaje con los resultados de la búsqueda
    :param y: Lista de resultados de la búsqueda
    :type y: list
    """
    if len(y) > 0:
        print("Se encontraron los siguientes empleados:")
        for i in range(len(y)):
            print(f"\n{y[i]}")
    else:
        print("No se encontró ningún empleado con los criterios dados")

def actualizar_vacaciones(empleados: dict, catalogo: list):
    """
    Función para actualizar el archivo de vacaciones_empleados.csv con la información de los empleados y el catálogo de vacaciones
    :param empleados: Diccionario con los empleados
    :type empleados: dict
    :param catalogo: Lista con el catálogo de vacaciones
    :type catalogo: list
    """
    hoy = datetime.today().date()
    # Leer última fecha guardada
    with open("ultima_fecha.txt", "r") as f:
        ultima_fecha = f.read()
    # Comparar fechas
    if str(hoy) != ultima_fecha:
        with open("vacaciones_empleados.csv", "r", encoding="utf-8") as arch_lec:
            with open("vacaciones_anteriores.csv", "w", newline="", encoding="utf-8") as arch_esc:
                lector = csv.reader(arch_lec)
                escritor = csv.writer(arch_esc)
                next(lector)
                escritor.writerow(["Tipo de Empleado", "Nombre", "Apellidos", "Número Empleado",
                                   "Fecha de contratación", "Antigüedad", "Vacaciones por ley",
                                   "Vacaciones por tipo de empleado","Días de vacaciones usados"])
                for fila in lector:
                    escritor.writerow([fila[0], fila[1], fila[2], fila[3],
                                       fila[4], fila[5], fila[6], fila[7],
                                       fila[8]])
    with open("ultima_fecha.txt", "w") as f:
        f.write(str(hoy))

    with open("vacaciones_empleados.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Tipo de Empleado", "Nombre", "Apellidos", "Número Empleado",
                         "Fecha de contratación", "Antigüedad", "Vacaciones por ley",
                         "Vacaciones por tipo de empleado","Días de vacaciones usados"])
        catalogo=cargar_catalogo()

        # Convertir catálogo a diccionario: {"1": dias, "2": dias, ...}
        catalogo_dict = {str(i[0]): int(i[1]) for i in catalogo}
        max_dias = int(catalogo[33][1])  # para antigüedad > 35

        with open("vacaciones_empleados.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Tipo de Empleado", "Nombre", "Apellidos", "Número Empleado",
                "Fecha de contratación", "Antigüedad", "Vacaciones por ley",
                "Vacaciones por tipo de empleado", "Días de vacaciones usados"
            ])

            for emp in empleados.values():
                ant = emp.antiguedad()

                # Fecha según tipo
                if emp.tipo_emp == "Temporal":
                    fecha = emp.fecha_inicio_contrato.strftime("%d-%m-%Y")
                else:
                    fecha = emp.fecha_contratacion.strftime("%d-%m-%Y")

                #  Vacaciones por ley
                if ant == 0:
                    vac_ley = 0
                elif ant > 35:
                    vac_ley = max_dias
                else:
                    vac_ley = catalogo_dict.get(str(ant), 0)

                # Vacaciones extra según tipo
                vac_extra = 0

                if emp.tipo_emp == "Temporal":
                    if ant == 0:
                        base = int(catalogo[0][1])
                    elif ant == 1:
                        base = int(catalogo[1][1])
                    else:
                        base = vac_ley + 2

                    vac_extra = emp.calc_vacaciones(base)
                    vac_ley = 0  # temporales no usan ley directa

                elif emp.tipo_emp == "Sindicalizado":
                    if ant > 0:
                        vac_extra = 5

                elif (emp.tipo_emp in ["De Confianza", "Confianza"]
                      and emp.nivel_confianza in ["Senior", "Directivo"]
                      and emp.jornada == "Completa"):
                    if ant > 0:
                        vac_extra = 3

                #  Escribir UNA sola vez
                writer.writerow([
                    emp.tipo_emp,
                    emp.nombre,
                    emp.apellidos,
                    emp.num_emp,
                    fecha,
                    ant,
                    vac_ley,
                    vac_extra,
                    0
                ])

def cargar_solicitudes():
    """
    Función para cargar las solicitudes desde un archivo CSV, calcular los días disponibles y actualizar los archivos de solicitudes y vacaciones
    :return: Diccionario con las solicitudes
    :rtype: dict
    """
    # Número de solicitud será la llave del diccionario
    solicitudes = {}
    with open("solicitudes.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # saltar encabezado
        for fila in reader:
            solicitud = Solicitudes(
                fila[0],  # numero solicitud
                fila[1],  # tipo empleado
                fila[2],  # numero empleado
                fila[3],  # dias disponibles
                fila[4],  # fecha solicitud
                fila[5],  # fecha inicio
                fila[6],  # fecha fin
                fila[7])  # estado
            # Guardar usando numero de solicitud
            solicitudes[str(fila[0])] = solicitud
    # CARGAR DIAS MAXIMOS
    dias_max = {}
    with open("vacaciones_empleados.csv", "r", encoding="utf-8") as lectura:
        lector = csv.reader(lectura)
        next(lector)
        for fila in lector:
            num_emp = fila[3]
            # dias acumulados + dias actuales
            dias_max[num_emp] = int(fila[6]) + int(fila[7])
    # CALCULAR DIAS USADOS
    dias_usados = {}
    for solicitud in solicitudes.values():
        if solicitud.estado == "Aprobada":
            num_emp = str(solicitud.num_emp)
            dias = (int(solicitud.dias_solicitados()) - int(solicitud.sab_dom()))
            # sumar solicitudes aprobadas
            dias_usados[num_emp] = dias_usados.get(num_emp, 0) + dias
    # ACTUALIZAR DIAS DISPONIBLES
    for solicitud in solicitudes.values():
        num_emp = str(solicitud.num_emp)
        if num_emp in dias_max:
            usados = dias_usados.get(num_emp, 0)
            solicitud.dias_disponibles = (dias_max[num_emp] - usados)
    # ESCRIBIR ARCHIVO ACTUALIZADO DE SOLICITUDES
    with open("solicitudes_empleados.csv", "w", newline="", encoding="utf-8") as file:
        escritor = csv.writer(file)
        escritor.writerow([
            "Número de Solicitud",
            "Tipo Empleado",
            "Número Empleado",
            "Días Disponibles",
            "Fecha Solicitud",
            "Fecha Inicio Vacaciones",
            "Fecha Fin Vacaciones",
            "Estado"])
        for solicitud in solicitudes.values():
            escritor.writerow(solicitud)
    # ACTUALIZAR vacaciones_empleados.csv
    with open("vacaciones_empleados.csv", "r", encoding="utf-8") as lectura:
        filas = list(csv.reader(lectura))
    # modificar filas
    for fila in filas[1:]:
        num_emp = fila[3]
        if num_emp in dias_usados:
            # columna 8 = dias usados
            fila[8] = dias_usados[num_emp]
    # reescribir archivo
    with open("vacaciones_empleados.csv", "w", newline="", encoding="utf-8") as escritura:
        escritor = csv.writer(escritura)
        escritor.writerows(filas)
    return solicitudes

def guardar_cambios_sol(solicitudes):
    """
    Función para guardar los cambios en el archivo de solicitudes.csv
    :param solicitudes: Diccionario con las solicitudes
    :type solicitudes: dict
    """
    with open("solicitudes.csv","w",newline="",encoding="utf-8") as file:
        escritor = csv.writer(file)
        escritor.writerow([
            "Número de Solicitud",
            "Tipo Empleado",
            "Número Empleado",
            "Días Disponibles",
            "Fecha Solicitud",
            "Fecha Inicio Vacaciones",
            "Fecha Fin Vacaciones",
            "Estado"])
        for solicitud in solicitudes.values():
            escritor.writerow(list(solicitud))

def guardar_cambios_emp(empleados):
    """
    Función para guardar los cambios en el archivo de empleados.csv
    :param empleados: Diccionario con los empleados
    :type empleados: dict
    """
    with open("empleados.csv","w",newline="",encoding="utf-8") as file:
        escritor = csv.writer(file)
        escritor.writerow(["Tipo de Empleado", "Nombre",
             "Apellidos", "Fecha de Nacimiento",
             "Dirección", "Número Empleado",
             "Correo Electrónico", "Teléfono",
             "Salario", "Puesto",
             "Departamento", "Día de descanso",
             "Fecha de contratación"])
        for empleado in empleados.values():
            escritor.writerow(list(empleado))

def info_vacaciones():
    """
    Función para cargar la información de vacaciones desde el archivo vacaciones_empleados.csv
    :return: Diccionario con la información de vacaciones
    :rtype: dict
    """
    with open("vacaciones_empleados.csv", "r", encoding="utf-8") as lectura:
        filas = list(csv.reader(lectura))
    info = {}
    for fila in filas[1:]:
        info[fila[3]] = [int(fila[6]) + int(fila[7]), int(fila[8])]
    return info

def busqueda_vacaciones(y:list):
    """
    Función para mostrar la información de vacaciones de los empleados encontrados en la búsqueda
    :param y: Lista de empleados encontrados en la búsqueda
    :type y: list
    """
    info=info_vacaciones()
    if len(y) == 0:
        print("No se encontró ningún empleado con los criterios que buscaste")
    else:
        print("\nSe encontró la siguiente información:")
        for elemento in y:
            num_emp = str(elemento.num_emp)
            if num_emp in info.keys():
                print(f"\n{elemento}")
                print(f"\nEl año actual es: {date.today().year} y "
                      f"la antigüedad del empleado es de "
                      f"{elemento.antiguedad()} años")
                print(f"Tiene {info[num_emp][0]} días de vacaciones asignados.")
                print(f"Ha usado {info[num_emp][1]} días de vacaciones.")
                print(f"Le quedan {info[num_emp][0] - info[num_emp][1]} días de vacaciones.")

def busqueda_solicitudes(y:list,solicitudes:dict, empleados):
    """
    Función para mostrar la información de las solicitudes de los empleados encontrados en la búsqueda
    :param y: Lista de empleados encontrados en la búsqueda
    :type y: list
    :param solicitudes: Diccionario con las solicitudes
    :type solicitudes: dict
    :param empleados: Diccionario con los empleados
    :type empleados: dict
    """
    print(y)
    print("\nSe encontraron los siguientes resultados:")
    if len(y)>0:
        if empleados is None:
            for item in solicitudes.values():
                for elemento in y:
                    if str(item.num_emp) == str(elemento.num_emp):
                        if elemento.tipo_emp == "Temporal":
                            fecha = elemento.fecha_inicio_contrato
                        else:
                            fecha = elemento.fecha_contratacion
                        print(f"| Número empleado: {elemento.num_emp}"
                          f"| Nombre: {elemento.nombre} {elemento.apellidos}"
                          f"\n| Puesto: {elemento.puesto}"
                          f"| Departamento: {elemento.departamento}"
                          f"\n| Fecha de contratación: "
                          f"{fecha.strftime('%d/%m/%Y')}"
                          f"| Antigüedad: {elemento.antiguedad()} años")
                        print(f"{item}\n")
        else:
            for item in empleados.values():
                for elemento in y:
                    if str(item.num_emp) == str(elemento.num_emp):
                        if item.tipo_emp == "Temporal":
                            fecha = item.fecha_inicio_contrato
                        else:
                            fecha = item.fecha_contratacion
                        print(f"| Número empleado: {item.num_emp}"
                              f"| Nombre: {item.nombre} {item.apellidos}"
                              f"| Tipo empleado: {item.tipo_emp}"
                              f"\n| Puesto: {item.puesto}"
                              f"| Departamento: {item.departamento}"
                              f"\n| Fecha de contratación: "
                              f"{fecha.strftime('%d/%m/%Y')}"
                              f"| Antigüedad: {item.antiguedad()} años")
                        print(f"{elemento}\n")
    else:
        print("No ingreso ningún elemento en la busqueda\n")

def pedir_cadena(mensaje:str):
    """
    Función para pedir una cadena de texto al usuario, validando que no contenga caracteres especiales o números
    :param mensaje: Mensaje a mostrar al usuario
    :type mensaje: str
    :return: Cadena de texto ingresada por el usuario
    :rtype: str
    """
    while True:
        cadena = input(mensaje).title().strip()
        x = cadena.replace(" ", "")
        if x.isalpha():
            return cadena
        print("Dato con caracteres especiales o números")

def pedir_num(mensaje:str):
    """
    Función para pedir un número al usuario, validando que sea un número válido
    :param mensaje: Mensaje a mostrar al usuario
    :type mensaje: str
    :return: Número ingresado por el usuario
    :rtype: float
    """
    while True:
        try:
            numero = float(input(mensaje))
            break
        except ValueError:
            print("Dato con letras, ingrese únicamente números")
    return numero

def pedir_fecha(mensaje:str):
    """
    Función para pedir una fecha al usuario, validando que sea una fecha válida
    :param mensaje: Mensaje a mostrar al usuario
    :type mensaje: str
    :return: Fecha ingresada por el usuario
    :rtype: str
    """
    print("Formato de las fechas: dd-mm-aaaa")
    while True:
        try:
            fecha = input(mensaje)
            valor1 = datetime.strptime(fecha, "%d-%m-%Y").date()
            break
        except ValueError:
            print("Dato inválido (Formato: dd-mm-aaaa)")
    return fecha


