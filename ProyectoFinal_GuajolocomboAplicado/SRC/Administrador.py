# Programa: Administrador.py
# Objetivo: Programa principal que permite al usuario interactuar con el sistema   
# de gestión de empleados y solicitudes de vacaciones.
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import date, datetime, timedelta
import csv, os
from validate_email import validate_email
from Clases import EmpleadoSin, EmpleadoConf, EmpleadoTemp, Funciones, Solicitudes
catalogo=Funciones.cargar_catalogo()
empleados=Funciones.cargar_empleados()
Funciones.actualizar_vacaciones(empleados,catalogo)
solicitudes=Funciones.cargar_solicitudes()
Funciones.guardar_cambios_sol(solicitudes)
opcion="0"
while opcion!="8":
    print("\nMenú de opciones:")
    print("1. Consultar a los empleados")
    print("2. Consultar los días de vacaciones")
    print("3. Consular las solicitudes de vacaciones")
    print("4. Dar de alta una nueva solicitud o actualizar los datos de una ya existente")
    print("5. Dar de alta un nuevo empleado o actualizar los datos de uno ya existente")
    print("6. Eliminar una solicitud o un conjunto de solicitudes de vacaciones")
    print("7. Eliminar a un empleado o conjunto de empleados")
    print("8. Salir")
    print("Nota: Se extremadamente específico con los criterios de búsqueda")
    opcion=input("Dígite la opción que desee: ")
    if opcion not in "12345678" or len(opcion)!=1:
        print("No se que deseas hacer.")
    else:
        match opcion:
            case "1":
                print("")
                op=""
                while op!="13":
                    print("\n1. Buscar por número de empleado")
                    print("2. Buscar por tipo de empleado")
                    print("3. Buscar por nombre completo del empleado")
                    print("4. Buscar por puesto del empleado")
                    print("5. Buscar por departamento de adscripción del empleado")
                    print("6. Buscar por nombre del sindicato")
                    print("7. Buscar por tipo de jornada")
                    print("8. Buscar por nivel de confianza del empleado")
                    print("9. Buscar por tipo de contrato")
                    print("10. Buscar por día de descanso del empleado")
                    print("11. Buscar por edad")
                    print("12. Buscar por antigüedad")
                    print("13. Regresar")
                    op = input("Dígite su opción: ")
                    opciones_validas = [str(i) for i in range(1, 14)] 
                    if op not in opciones_validas:
                        print("No se que deseas hacer.")
                    else:
                        match op:
                            case "1":
                                p = Funciones.crit_busqueda("el número del empleado", "0")
                                y = []
                                for key in empleados:
                                    Funciones.mensaje(y)
                                    if Funciones.busqueda(str(empleados[key].num_emp), "0", p):
                                        y.append(empleados[key])
                            case "2":
                                p = Funciones.crit_busqueda("el tipo de empleado", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(empleados[key].tipo_emp, "0", p):
                                        y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "3":
                                p = Funciones.crit_busqueda("el nombre completo del empleado", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(empleados[key].nombre + empleados[key].apellidos, "0", p):
                                        y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "4":
                                p = Funciones.crit_busqueda("el puesto del empleado", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(empleados[key].puesto, "0", p):
                                        y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "5":
                                p = Funciones.crit_busqueda("el departamento de adscripción:", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(empleados[key].departamento, "0", p):
                                        y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "6":
                                p = Funciones.crit_busqueda("el nombre del sindicato", "0")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp == "Sindicalizado":
                                        if Funciones.busqueda(empleados[key].sindicato, "0", p):
                                            y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "7":
                                p = Funciones.crit_busqueda("el tipo de jornada", "0")
                                print(p)
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp in ["Confianza", "De Confianza"]:
                                        if Funciones.busqueda(empleados[key].jornada, "0", p):
                                            y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "8":
                                p = Funciones.crit_busqueda("el grado de confianza", "0")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp in ["Confianza", "De Confianza"]:
                                        if Funciones.busqueda(empleados[key].nivel_confianza, "0", p):
                                            y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "9":
                                p = Funciones.crit_busqueda("el tipo de contrato", "0")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp == "Temporal":
                                        if Funciones.busqueda(empleados[key].tipo_contrato, "0", p):
                                            y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "10":
                                p = Funciones.crit_busqueda("el día de descanso", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(empleados[key].dia_descanso, "0", p):
                                            y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "11":
                                p = Funciones.crit_busqueda("la edad a buscar", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(str(empleados[key].edad()), "0", p):
                                        y.append(empleados[key])
                                Funciones.mensaje(y)
                            case "12":
                                p = Funciones.crit_busqueda("la antigüedad", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(str(empleados[key].antiguedad()), "0", p):
                                        y.append(empleados[key])
                                Funciones.mensaje(y)
            case "2":
                print("")
                op = ""
                while op != "10":
                    print("1. Buscar por tipo de empleado y por departamento de adscripción")
                    print("2. Buscar por departamento de adscripción y por nivel de confianza")
                    print("3. Buscar por departamento de adscripción y por tipo de contrato")
                    print("4. Buscar por departamento de adscripción y puesto")
                    print("5. Buscar por fecha de contratación")
                    print("6. Buscar por antigüedad")
                    print("7. Buscar por sindicato")
                    print("8. Buscar por mes y año de contratación")
                    print("9. Buscar por edad y sueldo")
                    print("10. Regresar")
                    op = input("Digite su opción: ")
                    opciones_validas = [str(i) for i in range(1, 11)]
                    if op not in opciones_validas:
                        print("No sé que deseas hacer")
                    else:
                        match op:
                            case "1":
                                p = Funciones.crit_busqueda("el tipo de empleado",
                                                            "el departamento de adscripción")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(str(empleados[key].tipo_emp), str(empleados[key].departamento), p):
                                        y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "2":
                                p = Funciones.crit_busqueda("el departamento de adscripción",
                                                            "el nivel de confianza")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp in ["Confianza", "De Confianza"]:
                                        if Funciones.busqueda(str(empleados[key].departamento),
                                                              str(empleados[key].nivel_confianza), p):
                                            y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "3":
                                p = Funciones.crit_busqueda("el departamento de adscripción",
                                                            "el puesto del empleado")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(str(empleados[key].departamento), str(empleados[key].puesto), p):
                                        y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "4":
                                p = Funciones.crit_busqueda("el departamento de adscripción",
                                                            "el tipo de contrato")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp == "Temporal":
                                        if Funciones.busqueda(str(empleados[key].departamento),
                                                              str(empleados[key].tipo_contrato), p):
                                            y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "5":
                                p = Funciones.crit_busqueda("la fecha de contratación", "0")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp in ("Sindicalizado","De Confianza", "Confianza"):
                                        if Funciones.busqueda(empleados[key].fecha_contratacion, "0", p):
                                            y.append(empleados[key])
                                    elif empleados[key].tipo_emp == "Temporal":
                                        if Funciones.busqueda(empleados[key].fecha_inicio_contrato, "0", p):
                                            y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "6":
                                p = Funciones.crit_busqueda("la antigüedad del empleado", "0")
                                y = []
                                for key in empleados:
                                    if Funciones.busqueda(empleados[key].antiguedad(), "0", p):
                                        y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "7":
                                p = Funciones.crit_busqueda("el sindicato del empleado", "0")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp == "Sindicalizado":
                                        if Funciones.busqueda(empleados[key].sindicato, "0", p):
                                            y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "8":
                                p = Funciones.crit_busqueda("el mes de contratación",
                                                            "el año de contratación")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp in ("Sindicalizado","De Confianza", "Confianza"):
                                        if Funciones.busqueda(str(empleados[key].fecha_contratacion.month),
                                                              str(empleados[key].fecha_contratacion.year), p):
                                            y.append(empleados[key])
                                    elif empleados[key].tipo_emp == "Temporal":
                                        if Funciones.busqueda(str(empleados[key].fecha_inicio_contrato.month),
                                                              str(empleados[key].fecha_inicio_contrato.year), p):
                                            y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
                            case "9":
                                p = Funciones.crit_busqueda("la edad del empleado",
                                                            "el año de contratación")
                                y = []
                                for key in empleados:
                                    if empleados[key].tipo_emp in ("Sindicalizado","De Confianza", "Confianza"):
                                        if Funciones.busqueda(str(empleados[key].edad()),
                                                              str(empleados[key].fecha_contratacion.year), p):
                                            y.append(empleados[key])
                                    elif empleados[key].tipo_emp == "Temporal":
                                        if Funciones.busqueda(str(empleados[key].edad()),
                                                              str(empleados[key].fecha_inicio_contrato.year), p):
                                            y.append(empleados[key])
                                Funciones.busqueda_vacaciones(y)
            case "3":
                print("")
                op=""
                while op!="4":
                    print("1. Buscar solicitudes por número de empleado")
                    print("2. Buscar solicitudes por estado de la solicitud")
                    print("3. Buscar solicitudes por tipo de empleado")
                    print("4. Regresar")
                    op=input("Ingrese la opción deseada")
                    match op:
                        case "1":
                            p = Funciones.crit_busqueda("numero de empleado", "0")
                            y = []
                            for key in empleados:
                                if Funciones.busqueda(str(empleados[key].num_emp), "0", p):
                                    y.append(empleados[key])
                            Funciones.busqueda_solicitudes(y, solicitudes, None)
                        case "2":
                            print("Estados validos: Rechazada, Pendiente, Aprobada")
                            p = Funciones.crit_busqueda("estado de la solicitud", "0")
                            y = []
                            for key in solicitudes:
                                if Funciones.busqueda(solicitudes[key].estado, "0", p):
                                    y.append(solicitudes[key])
                            Funciones.busqueda_solicitudes(y, solicitudes, empleados)
                        case "3":
                            print("Tipo de empleado: Sindicalizado, Confianza, Temporal")
                            p = Funciones.crit_busqueda("tipo de empleado", "0")
                            y = []
                            for key in solicitudes:
                                if Funciones.busqueda(solicitudes[key].tipo_emp, "0", p):
                                    y.append(solicitudes[key])
                            Funciones.busqueda_solicitudes(y, solicitudes, empleados)

            case "4":
                info = Funciones.info_vacaciones()
                op = ""
                while op != "3":
                    print("¿Que desea hacer?")
                    print("1. Dar de alta una solicitud")
                    print("2. Modificar los datos de una solicitud")
                    print("3. Regresar")
                    op = input("Ingrese la opción deseada: ")
                    if op not in ["1", "2", "3"]:
                        print("Opcion no valida")
                    else:
                        match op:
                            case "1":
                                num_emp = input("Ingrese el tipo de número de empleado que realiza la solicitud: ")
                                if num_emp in empleados.keys():
                                    print("Se ha encontrado el empleado")
                                    lista = [int(keys) for keys in solicitudes.keys()]
                                    if len(solicitudes) == 0:
                                        num_sol = 1
                                    else:
                                        num_sol = max(lista) + 1
                                    fecha_sol = date.today()
                                    dias_disp = info[str(num_emp)][0] - info[str(num_emp)][1]
                                    inicio_vac = Funciones.pedir_fecha("Ingrese la fecha de inicio de vaciones: ")
                                    anticipacion = (datetime.strptime(inicio_vac, "%d-%m-%Y").date() - fecha_sol).days
                                    if anticipacion >= 7:
                                        while True:
                                            try:
                                                dias_solicitados = int(input("Ingrese cuantos días solicita: "))
                                                if dias_solicitados <= 0:
                                                    print("Debe solicitar al menos un día")
                                                    continue
                                                break
                                            except ValueError:
                                                print("Por favor ingrese un número entero")
                                        fin_vac = (datetime.strptime(inicio_vac, "%d-%m-%Y").date()
                                                   + timedelta(days=dias_solicitados - 1))
                                        sabados = 0
                                        domingos = 0
                                        inicio = datetime.strptime(inicio_vac, "%d-%m-%Y").date()
                                        while inicio <= fin_vac:
                                            if inicio.weekday() == 5:
                                                sabados += 1
                                            elif inicio.weekday() == 6:
                                                domingos += 1
                                            inicio += timedelta(days=1)
                                        sab_dom = sabados + domingos
                                        if (dias_solicitados - sab_dom) <= dias_disp:
                                            conflicto = False
                                            for key in solicitudes:
                                                if solicitudes[key].num_emp == empleados[num_emp].num_emp:
                                                    inicio_existente = solicitudes[key].inicio
                                                    fin_existente = solicitudes[key].fin
                                                    if inicio <= fin_existente and fin_vac >= inicio_existente:
                                                        conflicto = True
                                                        break
                                            if conflicto:
                                                print("Ya existe una solicitud en ese rango de fechas")
                                            else:
                                                sol = Solicitudes.Solicitudes(
                                                    str(num_sol),
                                                    empleados[num_emp].tipo_emp,
                                                    empleados[num_emp].num_emp,
                                                    dias_disp,
                                                    fecha_sol.strftime("%d-%m-%Y"),
                                                    inicio_vac,
                                                    fin_vac.strftime("%d-%m-%Y"),
                                                    "Pendiente")
                                                solicitudes[str(num_sol)] = sol
                                                print(solicitudes[str(num_sol)])
                                                Funciones.guardar_cambios_sol(solicitudes)
                                                solicitudes = Funciones.cargar_solicitudes()
                                                Funciones.actualizar_vacaciones(empleados, catalogo)
                                        else:
                                            print("El empleado no cuenta con días suficientes")
                                    else:
                                        print("No se puede realizar la solicitud, "
                                              "se requieren mínimo 7 días de anticipación")
                                else:
                                    print("El empleado que ingreso no es válido")
                            case "2":
                                ide = input("Ingrese el número de solicitud a modificar: ")
                                if ide in solicitudes.keys():
                                    op = ""
                                    while op != "4":
                                        fecha_act = date.today()
                                        print("1. Cambiar la fecha de inicio de vacaciones")
                                        print("2. Cambiar la cantidad de días solicitados")
                                        print("3. Cambiar el estado de la solicitud")
                                        print("4. Regresar y guardar cambios")
                                        op = input("Ingrese la acción a realizar: ")
                                        if op not in "1234" or len(op) != 1:
                                            print("Opción no valida")
                                        else:
                                            match op:
                                                case "1":
                                                    # solicitudes[ide].inicio y solicitudes[ide].fin regresan dates
                                                    num_emp = solicitudes[ide].num_emp
                                                    fecha_inicio_anterior = solicitudes[ide].inicio
                                                    fecha_fin_anterior = solicitudes[ide].fin
                                                    dias_solicitados = (fecha_fin_anterior - fecha_inicio_anterior).days + 1
                                                    nuevo_inicio = Funciones.pedir_fecha(
                                                        "Ingrese la nueva fecha de inicio de vacaciones: ")
                                                    nuevo_inicio_fecha = datetime.strptime(nuevo_inicio, "%d-%m-%Y").date()
                                                    if fecha_act < nuevo_inicio_fecha:
                                                        anticipacion = (nuevo_inicio_fecha - fecha_act).days
                                                        if anticipacion >= 7:
                                                            nuevo_fin = (nuevo_inicio_fecha + timedelta(
                                                                days=dias_solicitados - 1))
                                                            conflicto = False
                                                            for key in solicitudes:
                                                                if key != ide:
                                                                    if solicitudes[key].num_emp == empleados[num_emp].num_emp:
                                                                        inicio_existente = solicitudes[key].inicio
                                                                        fin_existente = solicitudes[key].fin
                                                                        if nuevo_inicio_fecha <= fin_existente and nuevo_fin >= inicio_existente:
                                                                            conflicto = True
                                                                            break
                                                            if conflicto:
                                                                print("Ya existe una solicitud en ese rango de fechas")
                                                            else:
                                                                solicitudes[ide].fecha_sol = fecha_act.strftime("%d-%m-%Y")
                                                                solicitudes[ide].inicio = nuevo_inicio
                                                                solicitudes[ide].fin = nuevo_fin.strftime("%d-%m-%Y")
                                                        else:
                                                            print("La solicitud debe tener mínimo 7 días de anticipación")
                                                    else:
                                                        print("No se puede realizar el cambio")
                                                    Funciones.guardar_cambios_sol(solicitudes)
                                                    solicitudes = Funciones.cargar_solicitudes()
                                                    Funciones.actualizar_vacaciones(empleados, catalogo)
                                                case "2":
                                                    num_emp = solicitudes[ide].num_emp
                                                    fecha_inicio = solicitudes[ide].inicio
                                                    fecha_fin_anterior = solicitudes[ide].fin
                                                    dias_disp = info[str(num_emp)][0] - info[str(num_emp)][1]
                                                    while True:
                                                        try:
                                                            dias_solicitados = int(
                                                                input("Ingrese la nueva cantidad de días a solicitar: "))
                                                            if dias_solicitados <= 0:
                                                                print("Debe solicitar al menos un día")
                                                                continue
                                                            break
                                                        except ValueError:
                                                            print("Por favor ingrese un número entero")
                                                    nuevo_fin = (fecha_inicio + timedelta(days=dias_solicitados - 1))
                                                    sabados = 0
                                                    domingos = 0
                                                    inicio = fecha_inicio
                                                    while inicio <= nuevo_fin:
                                                        if inicio.weekday() == 5:
                                                            sabados += 1
                                                        elif inicio.weekday() == 6:
                                                            domingos += 1
                                                        inicio += timedelta(days=1)
                                                    sab_dom = sabados + domingos
                                                    if (dias_solicitados - sab_dom) <= dias_disp:
                                                        conflicto = False
                                                        for key in solicitudes:
                                                            if key != ide:
                                                                if solicitudes[key].num_emp == empleados[num_emp].num_emp:
                                                                    inicio_existente = solicitudes[key].inicio
                                                                    if nuevo_fin >= inicio_existente:
                                                                        conflicto = True
                                                                        break
                                                        if conflicto:
                                                            print("Ya existe una solicitud en ese rango de fechas")
                                                        else:
                                                            solicitudes[ide].fin = nuevo_fin.strftime("%d-%m-%Y")
                                                    else:
                                                        print("No se cuentan con los días suficientes para realizar el cambio")
                                                    Funciones.guardar_cambios_sol(solicitudes)
                                                    solicitudes = Funciones.cargar_solicitudes()
                                                    Funciones.actualizar_vacaciones(empleados, catalogo)
                                                case "3":
                                                    num_emp = solicitudes[ide].num_emp
                                                    fecha_inicio = solicitudes[ide].inicio
                                                    fecha_fin = solicitudes[ide].fin
                                                    dias_solicitados = (fecha_fin - fecha_inicio).days + 1
                                                    dias_disp = info[str(num_emp)][0] - info[str(num_emp)][1]
                                                    while True:
                                                        print("Ingresa uno de los siguientes estados:")
                                                        estado = Funciones.pedir_cadena(
                                                            "Ingrese el nuevo estado de la solicitud:")
                                                        if estado in ["Aprobada", "Pendiente", "Rechazada"]:
                                                            break
                                                        else:
                                                            print("No ingresaste uno de los estados aceptados")
                                                    if estado == "Rechazada" or estado == "Pendiente":
                                                        solicitudes[ide].estado = estado
                                                    else:
                                                        sabados = 0
                                                        domingos = 0
                                                        while fecha_inicio <= fecha_fin:
                                                            if fecha_inicio.weekday() == 5:
                                                                sabados += 1
                                                            elif fecha_inicio.weekday() == 6:
                                                                domingos += 1
                                                            fecha_inicio += timedelta(days=1)
                                                        sab_dom = sabados + domingos
                                                        if (dias_solicitados - sab_dom) <= dias_disp:
                                                            solicitudes[ide].estado = estado
                                                    Funciones.guardar_cambios_sol(solicitudes)
                                                    solicitudes = Funciones.cargar_solicitudes()
                                                    Funciones.actualizar_vacaciones(empleados, catalogo)
            case "5":
                op=""
                while op!="3":
                    print("¿Que desea hacer?")
                    print("1. Dar de alta un empleado")
                    print("2. Modificar los datos de un empleado")
                    print("3. Regresar")
                    op = input("Ingrese la opción deseada: ")
                    if op not in ["1", "2", "3"]:
                        print("Opcion no valida")
                    else:
                        match op:
                            case "1":
                                print("")
                                while True:
                                    tipo_emp = Funciones.pedir_cadena("Ingrese el tipo de empleado a crear: ")
                                    if tipo_emp in ["Sindicalizado","De Confianza", "Confianza", "Temporal"]:
                                        break
                                    else:
                                        print("Opción no valida, Tipos de empleado (Sindicalizado, Confianza, Temporal)")
                                nom = Funciones.pedir_cadena("Ingrese el nombre del empleado: ")
                                apellidos = Funciones.pedir_cadena("Ingrese los apellidos del empleado: ")
                                fecha_nac = Funciones.pedir_fecha("Ingrese la fecha de nacimiento del empleado: ")
                                direccion = input("Ingrese la dirección del empleado: ")
                                lista = [int(keys) for keys in empleados.keys()]
                                num_emp = max(lista) + 1
                                while True:
                                    correo = input("Ingrese el correo electrónico del empleado: ")
                                    if validate_email(correo):
                                        break
                                    else:
                                        print("Correo inválido, intente otro")
                                while True:
                                    print("Longitud del número de teléfono: 10 dígitos (Puedes poner espacios o guíones)")
                                    num_tel = input("Ingrese el número de teléfono del empleado: ")
                                    telefono = num_tel.replace(" ", "").replace("-", "")
                                    if telefono.isdigit() and len(telefono) == 10:
                                        print("Teléfono válido")
                                        break
                                    else:
                                        print("Teléfono inválido")
                                salario = Funciones.pedir_num("Ingrese el salario del empleado: ")
                                puesto = Funciones.pedir_cadena("Ingrese el puesto del empleado: ")
                                departamento = Funciones.pedir_cadena("Ingrese el departamento de adscripción del empleado: ")
                                while True:
                                    dia_rest = Funciones.pedir_cadena("Ingrese el dia de descanso del empleado: ")
                                    if dia_rest in ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]:
                                        break
                                    else:
                                        print("Día no reconocido, ten cuidado con la escritura del día")
                                while True:
                                    fecha_contr = Funciones.pedir_fecha(
                                        "Ingrese la fecha de contratación o inicio de contrato del empleado: ")
                                    if datetime.strptime(fecha_contr, "%d-%m-%Y") > datetime.strptime(fecha_nac, "%d-%m-%Y"):
                                        break
                                    else:
                                        print("La fecha de contratación no puede ser menor a la fecha de nacimiento del empleado")
                                if tipo_emp == "Sindicalizado":
                                    sindicato = Funciones.pedir_cadena("Ingrese el sindicato del empleado: ")
                                    emp = EmpleadoSin.EmpleadoSin(tipo_emp, nom, apellidos, fecha_nac, direccion, num_emp,
                                                                  correo, telefono, salario, puesto, departamento, dia_rest,
                                                                  fecha_contr, sindicato)
                                    print("\nEl empleado se ha dado de alta correctamente:")
                                    empleados[str(emp.num_emp)] = emp
                                    print(empleados[str(emp.num_emp)])
                                if tipo_emp in ["Confianza", "De Confianza"]:
                                    while True:
                                        print("Niveles de confianza aceptados: Junior, Senior, Directivo")
                                        nivel_confianza = Funciones.pedir_cadena("Ingrese el nivel de confianza del empleado: ")
                                        if nivel_confianza not in ["Junior", "Senior", "Directivo"]:
                                            print("Dato ínvalido, intente de nuevo")
                                        else:
                                            break
                                    while True:
                                        print("Tipos de Jornada: Medio Tiempo, Completa")
                                        jornada = Funciones.pedir_cadena("Ingrese la jornada del empleado: ")
                                        if jornada not in ["Medio Tiempo", "Completa", "MedioTiempo"]:
                                            print("Dato ínvalido, intente de nuevo")
                                        else:
                                            break
                                    emp = EmpleadoConf.EmpleadoConf(tipo_emp, nom, apellidos, fecha_nac, direccion, num_emp,
                                                                    correo, telefono, salario, puesto, departamento, dia_rest,
                                                                    fecha_contr, nivel_confianza, jornada)
                                    print("\nEl empleado se ha dado de alta correctamente:")
                                    empleados[str(emp.num_emp)] = emp
                                    print(empleados[str(emp.num_emp)])
                                if tipo_emp == "Temporal":
                                    while True:
                                        fecha_fin = Funciones.pedir_fecha("Ingrese la fecha de fin de contrato del empleado: ")
                                        if datetime.strptime(fecha_contr, "%d-%m-%Y") < datetime.strptime(fecha_fin, "%d-%m-%Y"):
                                            break
                                        else:
                                            print("La fecha de fin de contrato no puede ser menor a la fecha de inicio de contrato")
                                    while True:
                                        print("Tipos de contrato: Obra, Temporada, Interinato")
                                        tipo_contr = Funciones.pedir_cadena("Ingrese el tipo de contrato del empleado: ")
                                        if tipo_contr in ["Obra", "Temporada", "Interinato"]:
                                            break
                                        else:
                                            print("Dato inválido intente de nuevo")
                                    emp = EmpleadoTemp.EmpleadoTemp(tipo_emp, nom, apellidos, fecha_nac, direccion, num_emp,
                                                                    correo, telefono, salario, puesto, departamento, dia_rest,
                                                                    tipo_contr, fecha_contr, fecha_fin)
                                    print("\nEl empleado se ha dado de alta correctamente:")
                                    empleados[str(emp.num_emp)] = emp
                                    print(empleados[str(emp.num_emp)])
                                Funciones.guardar_cambios_emp(empleados)
                                empleados = Funciones.cargar_empleados()
                                Funciones.actualizar_vacaciones(empleados, catalogo)
                            case "2":
                                ide = input("Ingrese el número del empleado a modificar: ")
                                if ide in empleados.keys():
                                    op = ""
                                    while op != "0":
                                        print("1. Cambiar la dirección del empleado")
                                        print("2. Cambiar el correo del empleado")
                                        print("3. Cambiar el teléfono del empleado")
                                        print("4. Cambiar el salario del empleado")
                                        print("5. Cambiar el puesto del empleado")
                                        print("6. Cambiar el día de descanso del empleado")
                                        print("7. Cambiar el departamento de adscripción del empleado")
                                        if empleados[ide].tipo_emp == "Sindicalizado":
                                            print("8. Cambiar el sindicato del empleado")
                                        elif empleados[ide].tipo_emp in ["Confianza", "De Confianza"]:
                                            print("8. Cambiar el nivel de confianza del empleado")
                                            print("9. Cambiar la jornada del empleado")
                                        elif empleados[ide].tipo_emp == "Temporal":
                                            print("8. Cambiar la fecha de fin de contrato del empleado")
                                        print("0. Regresar y guardar cambios")
                                        op = input("Ingrese la acción a realizar: ")
                                        if op not in "012345678" or len(op) != 1:
                                            print("Opción no valida")
                                        else:
                                            match op:
                                                case "1":
                                                    direccion = input("Ingrese la nueva dirección del empleado: ")
                                                    empleados[ide].direccion = direccion
                                                case "2":
                                                    while True:
                                                        correo = input("Ingrese el nuevo correo electrónico del empleado: ")
                                                        if validate_email(correo):
                                                            empleados[ide].mail = correo
                                                            break
                                                        else:
                                                            print("Correo inválido, intente otro")
                                                case "3":
                                                    while True:
                                                        print(
                                                            "Longitud del número de teléfono: 10 dígitos (Puedes poner espacios o guíones)")
                                                        num_tel = input("Ingrese el número de teléfono del empleado: ")
                                                        telefono = num_tel.replace(" ", "").replace("-", "")
                                                        if telefono.isdigit() and len(telefono) == 10:
                                                            print("Teléfono válido")
                                                            empleados[ide].telefono = telefono
                                                            break
                                                        else:
                                                            print("Teléfono inválido")
                                                case "4":
                                                    salario = Funciones.pedir_num("Ingrese el nuevo salario del empleado: ")
                                                    empleados[ide].salario = salario
                                                case "5":
                                                    puesto = Funciones.pedir_cadena("Ingrese el nuevo puesto del empleado: ")
                                                    empleados[ide].puesto = puesto
                                                case "6":
                                                    while True:
                                                        dia_rest = Funciones.pedir_cadena(
                                                            "Ingrese el nuevo dia de descanso del empleado: ")
                                                        if dia_rest in ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes",
                                                                        "Sábado", "Domingo"]:
                                                            empleados[ide].dia_descanso = dia_rest
                                                            break
                                                        else:
                                                            print("Día no reconocido, ten cuidado con la escritura del día")
                                                case "7":
                                                    departamento = Funciones.pedir_cadena(
                                                        "Ingrese el nuevo departamento de adscripicón del empleado: ")
                                                    empleados[ide].departamento= departamento
                                                case "8":
                                                    if empleados[ide].tipo_emp == "Sindicalizado":
                                                        sindicato = Funciones.pedir_cadena(
                                                            "Ingrese el nuevo sindicato del empleado: ")
                                                        empleados[ide].sindicato = sindicato
                                                    elif empleados[ide].tipo_emp in ["Confianza", "De Confianza"]:
                                                        while True:
                                                            print("Niveles de confianza aceptados: Junior, Senior, Directivo")
                                                            nivel_confianza = Funciones.pedir_cadena(
                                                                "Ingrese el nivel de confianza del empleado: ")
                                                            if nivel_confianza not in ["Junior", "Senior", "Directivo"]:
                                                                print("Dato ínvalido, intente de nuevo")
                                                            else:
                                                                empleados[ide].nivel_confianza = nivel_confianza
                                                                break
                                                    elif empleados[ide].tipo_emp == "Temporal":
                                                        while True:
                                                            fecha_fin = Funciones.pedir_fecha(
                                                                "Ingrese la fecha de fin de contrato del empleado: ")
                                                            if empleados[ide].fecha_inicio_contrato < datetime.strptime(
                                                                    fecha_fin, "%d-%m-%Y").date():
                                                                empleados[ide].fecha_fin_contrato = fecha_fin
                                                                break
                                                            else:
                                                                print(
                                                                    "La fecha de fin de contrato no puede ser menor a la fecha de inicio de contrato")
                                                case "9":
                                                    if empleados[ide].tipo_emp in ["Confianza", "De Confianza"]:
                                                        while True:
                                                            print("Tipos de Jornada: Medio Tiempo, Completa")
                                                            jornada = Funciones.pedir_cadena(
                                                                "Ingrese la jornada del empleado: ")
                                                            if jornada not in ["Medio Tiempo", "Completa", "MedioTiempo"]:
                                                                print("Dato ínvalido, intente de nuevo")
                                                            else:
                                                                empleados[ide].jornada = jornada
                                                                break
                                                    else:
                                                        print("Opción no válida")
                                                        continue
                                    Funciones.guardar_cambios_emp(empleados)
                                    empleados = Funciones.cargar_empleados()
                                    Funciones.actualizar_vacaciones(empleados, catalogo)
            case "6":
                y=[]
                op=""
                while op != "5":
                    print("1. Ingresar una solicitud a eliminar")
                    print("2. Ingresar una lista de solicitudes a eliminar")
                    print("3. Eliminar las solicitudes seleccionados")
                    print("4. Borrar lista de solicitudes seleccionados")
                    print("5. Regresar")
                    op = input("Digite su opción: ")
                    if op not in "12345" or len(op) != 1:
                        print("No se que deseas hacer")
                    else:
                        match op:
                            case "1":
                                o = ""
                                while o != "4":
                                    print("1. Agregar a la lista para eliminar por el número de solicitud")
                                    print("2. Agregar a la lista para eliminar por número de empleado y por la fecha de solicitud de vacaciones")
                                    print("3. Agregar a la lista para eliminar por número de empleado y por la fecha de inicio de vacaciones")
                                    print("4. Regresar")
                                    o = input("Ingrese la opción deseada: ")
                                    if o not in "1234" or len(o) != 1:
                                        print("No se que desas hacer")
                                    else:
                                        match o:
                                            case "1":
                                                valor = input(f"Ingrese el número de solicitud: ").replace(" ", "").title()
                                                for key in solicitudes:
                                                    if str(solicitudes[key].num_sol) == valor:
                                                        if solicitudes[key] not in y:
                                                            y.append(solicitudes[key])
                                                            print("Se agrego correctamente la solicitud")
                                            case "2":
                                                valor1 = input(f"Ingrese el número de empleado: ").replace(" ", "").title()
                                                while True:
                                                    try:
                                                        valor2 = input(f"Ingrese la fecha de solicitud: ")
                                                        x = datetime.strptime(valor2, "%d-%m-%Y").date()
                                                        break
                                                    except ValueError:
                                                        print("Dato inválido (Formato: dd-mm-aaaa)")
                                                for key in solicitudes:
                                                    if (str(solicitudes[key].num_emp) == valor1 and
                                                            solicitudes[key].fecha_sol.strftime("%d-%m-%Y") == valor2):
                                                        if solicitudes[key] not in y:
                                                            y.append(solicitudes[key])
                                                            print("Se agrego correctamente la solicitud")
                                            case "3":
                                                valor1 = input(f"Ingrese el número de empleado: ").replace(" ", "").title()
                                                while True:
                                                    try:
                                                        valor2 = input(f"Ingrese la fecha de inicio de vacaciones: ")
                                                        x = datetime.strptime(valor2, "%d-%m-%Y").date()
                                                        break
                                                    except ValueError:
                                                        print("Dato inválido (Formato: dd-mm-aaaa)")
                                                for key in solicitudes:
                                                    if (str(solicitudes[key].num_emp) == valor1 and
                                                            solicitudes[key].inicio.strftime("%d-%m-%Y") == valor2):
                                                        if solicitudes[key] not in y:
                                                            y.append(solicitudes[key])
                                                            print("Se agrego correctamente la solicitud")
                            case "2":
                                o = ""
                                while o != "4":
                                    print("1. Agregar a la lista para eliminar por el número de empleado")
                                    print("2. Agregar a la lista para eliminar por el estado de la solicitud")
                                    print("3. Agregar a la lista para eliminar por tipo de empleado")
                                    print("4. Regresar")
                                    o = input("Ingrese la opción deseada: ")
                                    if o not in "1234" or len(o) != 1:
                                        print("No se que desas hacer")
                                    else:
                                        match o:
                                            case "1":
                                                valor = input("Ingrese el número de empleado: ")
                                                for key in solicitudes:
                                                    if str(solicitudes[key].num_emp) == valor:
                                                        if solicitudes[key] not in y:
                                                            y.append(solicitudes[key])
                                            case "2":
                                                print("Estados válidos: Rechazada, Pendiente, Aprobada")
                                                while True:
                                                    valor = Funciones.pedir_cadena("Ingrese el estado de la solicitud: ")
                                                    if valor in ["Rechazada", "Pendiente", "Aprobada"]:
                                                        break
                                                    else:
                                                        print("Estado de solicitud inválido")
                                                for key in solicitudes:
                                                    if str(solicitudes[key].estado) == valor:
                                                        if solicitudes[key] not in y:
                                                            y.append(solicitudes[key])
                                            case "3":
                                                print("Tipos de empleado válidos: Sindicalizado, Confianza, Temporal")
                                                while True:
                                                    valor = Funciones.pedir_cadena("Ingrese el tipo de empleado: ")
                                                    if valor in ["Sindicalizado","De Confianza", "Confianza", "Temporal"]:
                                                        break
                                                    else:
                                                        print("Tipo de empleado inválido")
                                                for key in solicitudes:
                                                    if str(solicitudes[key].tipo_emp) == valor:
                                                        if solicitudes[key] not in y:
                                                            y.append(solicitudes[key])
                            case "3":
                                print("Esta seguro de borrar a las solicitudes seleccionados:")
                                print("1. Sí")
                                print("2. No")
                                op = input("Digite su opción: ")
                                if op not in "12" or len(op) != 1:
                                    print("No se que deseas hacer")
                                else:
                                    match op:
                                        case "1":
                                            solicitudes_existentes = set()
                                            if len(y) > 0:
                                                archivo_existe = os.path.isfile("solicitudes_borradas.csv")
                                                with open("solicitudes_borradas.csv", "a", newline="",
                                                          encoding="utf-8") as file:
                                                    escritor = csv.writer(file)
                                                    if os.path.isfile("solicitudes_borradas.csv"):
                                                        with open("solicitudes_borradas.csv", "r", newline="",
                                                                  encoding="utf-8") as arch:
                                                            lector = csv.reader(arch)
                                                            next(lector, None)  # Saltar encabezados
                                                            for fila in lector:
                                                                solicitudes_existentes.add(fila[0])
                                                    if not archivo_existe:
                                                        escritor.writerow([
                                                            "Número de Solicitud",
                                                            "Tipo Empleado",
                                                            "Número Empleado",
                                                            "Días Disponibles",
                                                            "Fecha Solicitud",
                                                            "Fecha Inicio Vacaciones",
                                                            "Fecha Fin Vacaciones",
                                                            "Estado"])
                                                    for i in y:
                                                        if str(i.num_sol) not in solicitudes_existentes:
                                                            escritor.writerow(i)
                                                            solicitudes_existentes.add(str(i.num_sol))
                                                for i in y:
                                                    solicitudes.pop(str(i.num_sol))
                                                Funciones.guardar_cambios_sol(solicitudes)
                                                y.clear()
                                                print("Las solicitudes fueron borrados correctamente")
                                                solicitudes = Funciones.cargar_solicitudes()
                                            else:
                                                print("Primero defina una lista de solicitudes a borrar")
                                        case "2":
                                            continue
                            case "4":
                                y.clear()
            case "7":
                y = []
                op = ""
                while op != "5":
                    print("1. Ingresar un empleado a eliminar")
                    print("2. Ingresar una lista de empleados a eliminar")
                    print("3. Eliminar los empleados seleccionados")
                    print("4. Borrar lista de empleados seleccionados")
                    print("5. Regresar")
                    op = input("Digite su opción: ")
                    if op not in "12345" or len(op) != 1:
                        print("No se que deseas hacer")
                    else:
                        match op:
                            case "1":
                                o = ""
                                while o != "4":
                                    print("1. Agregar a la lista para eliminar por el número de empleado")
                                    print("2. Agregar a la lista para eliminar por nombre completo")
                                    print("3. Agregar a la lista para eliminar por dirección")
                                    print("4. Regresar")
                                    o = input("Ingrese la opción deseada: ")
                                    if o not in "1234" or len(o) != 1:
                                        print("No se que desas hacer")
                                    else:
                                        match o:
                                            case "1":
                                                p = Funciones.crit_busqueda("el número del empleado", "0")
                                                for key in empleados:
                                                    if Funciones.busqueda(str(empleados[key].num_emp), "0", p):
                                                        if empleados[key] not in y:
                                                            y.append(empleados[key])
                                                            print("Se agrego correctamente al empleado")
                                            case "2":
                                                p = Funciones.crit_busqueda("el nombre completo del empleado", "0")
                                                for key in empleados:
                                                    if Funciones.busqueda(
                                                            empleados[key].nombre + empleados[key].apellidos, "0", p):
                                                        if empleados[key] not in y:
                                                            y.append(empleados[key])
                                                            print("Se agrego correctamente al empleado")
                                            case "3":
                                                p = Funciones.crit_busqueda("el teléfono del empleado", "0")
                                                for key in empleados:
                                                    if Funciones.busqueda(empleados[key].telefono, "0", p):
                                                        if empleados[key] not in y:
                                                            y.append(empleados[key])
                                                            print("Se agrego correctamente al empleado")
                            case "2":
                                o = ""
                                while o != "4":
                                    print("1. Agregar a la lista para eliminar por el departamento de adscripción")
                                    print("2. Agregar a la lista para eliminar por sindicato")
                                    print("3. Agregar a la lista para eliminar por nivel de confianza")
                                    print("4. Regresar")
                                    o = input("Ingrese la opción deseada: ")
                                    if o not in "1234" or len(o) != 1:
                                        print("No se que desas hacer")
                                    else:
                                        match o:
                                            case "1":
                                                p = Funciones.crit_busqueda("el departamento de adscripción",
                                                                            "0")
                                                for key in empleados:
                                                    if Funciones.busqueda(str(empleados[key].departamento), "0", p):
                                                        if empleados[key] not in y:
                                                            y.append(empleados[key])
                                                            print("Se agregaron correctamente los empleados")
                                            case "2":
                                                p = Funciones.crit_busqueda("el sindicato del empleado", "0")
                                                for key in empleados:
                                                    if empleados[key].tipo_emp == "Sindicalizado":
                                                        if Funciones.busqueda(empleados[key].sindicato, "0", p):
                                                            if empleados[key] not in y:
                                                                y.append(empleados[key])
                                                                print("Se agregaron correctamente los empleados")
                                            case "3":
                                                p = Funciones.crit_busqueda("el grado de confianza", "0")
                                                for key in empleados:
                                                    if empleados[key].tipo_emp in ["Confianza", "De Confianza"]:
                                                        if Funciones.busqueda(empleados[key].nivel_confianza, "0", p):
                                                            if empleados[key] not in y:
                                                                y.append(empleados[key])
                                                                print("Se agregaron correctamente los empleados")
                            case "3":
                                print("Esta seguro de borrar a las empleados seleccionados:")
                                print("1. Sí")
                                print("2. No")
                                op = input("Digite su opción: ")
                                if op not in "12" or len(op) != 1:
                                    print("No se que deseas hacer")
                                else:
                                    match op:
                                        case "1":
                                            empleados_existentes = set()
                                            if len(y) > 0:
                                                archivo_existe = os.path.isfile("empleados_borrados.csv")
                                                with open("empleados_borrados.csv", "a", newline="",
                                                          encoding="utf-8") as file:
                                                    escritor = csv.writer(file)
                                                    if os.path.isfile("empleados_borrados.csv"):
                                                        with open("empleados_borrados.csv", "r", newline="",
                                                                  encoding="utf-8") as arch:
                                                            lector = csv.reader(arch)
                                                            next(lector, None)  # Saltar encabezados
                                                            for fila in lector:
                                                                empleados_existentes.add(fila[5])
                                                    if not archivo_existe:
                                                        escritor.writerow([
                                                            "Tipo de Empleado", "Nombre", "Apellidos",
                                                            "Fecha de Nacimiento", "Dirección",
                                                            "Número Empleado", "Correo Electrónico",
                                                            "Telefono", "Salario", "Puesto",
                                                            "Departamento", "Día de descanso",
                                                            "Fecha de contratación"])
                                                    for i in y:
                                                        if str(i.num_emp) not in empleados_existentes:
                                                            escritor.writerow(i)
                                                            empleados_existentes.add(str(i.num_emp))
                                                for i in y:
                                                    empleados.pop(str(i.num_emp))
                                                Funciones.guardar_cambios_emp(empleados)
                                                y.clear()
                                                print("Los empleados fueron borrados correctamente")
                                                empleados = Funciones.cargar_empleados()
                                            else:
                                                print("Primero defina una lista de empleados a borrar")
                                        case "2":
                                            continue
                            case "4":
                                y.clear()
            case "8":
                break
