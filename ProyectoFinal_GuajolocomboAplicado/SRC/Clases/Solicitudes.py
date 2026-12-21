# Programa: Vacaciones
# Objetivo: Clase de objetos que define las posibles vacaciones de los empleados
#           según que tipo de empleado solicita las vacaiones
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import datetime,timedelta

estados_validos=("Rechazada","Pendiente", "Aprobada")

class Solicitudes:
    def __init__(self,num_sol,tipo_empleado, num_empleado,
                 dias_disponibles, fecha_sol ,inicio, fin,estado):
        """
        Constructor de la clase Solicitudes
        :param num_sol: Número de solicitud
        :param tipo_empleado: Tipo de empleado
        :param num_empleado: Número de empleado
        :param dias_disponibles: Días disponibles
        :param fecha_sol: Fecha de la solicitud
        :param inicio: Fecha de inicio
        :param fin: Fecha de fin
        :param estado: Estado de la solicitud
        """
        self.__num_sol = num_sol
        self.__tipo_emp = tipo_empleado
        self.__num_emp = num_empleado
        self.__dias_disponibles = dias_disponibles
        self.__fecha_sol = datetime.strptime(fecha_sol,"%d-%m-%Y").date()
        self.__inicio = datetime.strptime(inicio,"%d-%m-%Y").date()
        self.__fin= datetime.strptime(fin,"%d-%m-%Y").date()
        self.__estado = estado

    @property
    def num_sol(self):
        """
        Número de solicitud
        :return: Número de solicitud
        :rtype: int
        """
        return self.__num_sol

    @property
    def tipo_emp(self):
        """
        Tipo de empleado
        :return: Tipo de empleado
        :rtype: str
        """
        return self.__tipo_emp

    @property
    def num_empleado(self):
        """
        Número de empleado
        :return: Número de empleado
        :rtype: int
        """
        return self.__num_emp

    @tipo_emp.setter
    def tipo_emp(self,tipo_empleado):
        """
        Tipo de empleado
        :param tipo_empleado: Tipo de empleado
        :type tipo_empleado: str
        """
        self.__tipo_emp = tipo_empleado

    @property
    def num_emp(self):
        """
        Número de empleado
        :return: Número de empleado
        :rtype: int
        """
        return self.__num_emp

    @num_empleado.setter
    def num_empleado(self,num_empleado):
        """
        Número de empleado
        :param num_empleado: Número de empleado
        :type num_empleado: int
        """
        self.__num_emp = num_empleado

    @property
    def dias_disponibles(self):
        """
        Días disponibles
        :return: Días disponibles
        :rtype: int
        """
        return self.__dias_disponibles

    @dias_disponibles.setter
    def dias_disponibles(self,dias_disponibles):
        """
        Días disponibles
        :param dias_disponibles: Días disponibles
        :type dias_disponibles: int
        """
        self.__dias_disponibles = dias_disponibles

    @property
    def fecha_sol(self):
        """
        Fecha de la solicitud
        :return: Fecha de la solicitud
        :rtype: datetime.date
        """
        return self.__fecha_sol

    @fecha_sol.setter
    def fecha_sol(self,fecha):
        """
        Fecha de la solicitud
        :param fecha: Fecha de la solicitud
        :type fecha: str
        """
        self.__fecha_sol = datetime.strptime(fecha,"%d-%m-%Y").date()

    @property
    def inicio(self):
        """
        Fecha de inicio
        :return: Fecha de inicio
        :rtype: datetime.date
        """
        return self.__inicio

    @inicio.setter
    def inicio(self,fecha):
        """
        Fecha de inicio
        :param fecha: Fecha de inicio
        :type fecha: str
        """
        self.__inicio = datetime.strptime(fecha, "%d-%m-%Y")

    @property
    def fin(self):
        """
        Fecha de fin
        :return: Fecha de fin
        :rtype: datetime.date
        """
        return self.__fin

    @fin.setter
    def fin(self,fecha):
        """
        Fecha de fin
        :param fecha: Fecha de fin
        :type fecha: str
        """
        self.__fin = datetime.strptime(fecha, "%d-%m-%Y")

    @property
    def estado(self):
        """
        Estado de la solicitud
        :return: Estado de la solicitud
        :rtype: str
        """
        return self.__estado

    @estado.setter
    def estado(self,estado):
        """
        Estado de la solicitud
        :param estado: Estado de la solicitud
        :type estado: str
        """
        self.__estado = (estado if estado in estados_validos else "Pendiente")

    def sab_dom(self):
        """
        Método para calcular el número de sábados y domingos entre dos fechas
        :return: Número de sábados y domingos entre dos fechas
        :rtype: int
        """
        inicio = self.__inicio
        fin = self.__fin
        sabados = 0
        domingos = 0
        fecha_actual = inicio
        while fecha_actual <= fin:
            if fecha_actual.weekday() == 5:
                sabados += 1
            elif fecha_actual.weekday() == 6:
                domingos += 1
            fecha_actual += timedelta(days=1)
        return sabados+domingos

    def dias_solicitados(self):
        """
        Método para calcular el número de días solicitados
        :return: Número de días solicitados
        :rtype: int
        """
        return (self.__fin - self.__inicio).days +1


    def __str__(self):
        """
        Método para mostrar la información de la solicitud       
        :return: Información de la solicitud
        :rtype: str
        """
        return(f"| Fecha de la solicitud: {self.fecha_sol.strftime('%d/%m/%Y')}"
               f"\n| Fecha inicio de vacaciones: "
               f"{self.__inicio.strftime('%d/%m/%Y')}"
               f"| Número de días solicitados: "
               f"{self.dias_solicitados()}"
               f"\n Fecha de fin de vacaciones: "
               f"{self.__fin.strftime('%d/%m/%Y')}"
               f"\n| Estado de la solicitud: "
               f"{self.__estado}")

    def __iter__(self):
        """
        Método para iterar sobre los atributos de la clase
        :return: Iterador sobre los atributos de la clase
        :rtype: iterator
        """
        return iter([self.__num_sol,self.__tipo_emp,self.__num_emp,
                 self.__dias_disponibles,self.__fecha_sol.strftime("%d-%m-%Y"),
                 self.__inicio.strftime("%d-%m-%Y"),
                 self.__fin.strftime("%d-%m-%Y"),self.__estado])
