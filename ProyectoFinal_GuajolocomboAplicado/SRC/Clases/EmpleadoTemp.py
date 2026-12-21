# Programa: EmpleadoTemp
# Objetivo: Superclase que agrupa los atributos de la clase Personas, hereda
#           todos sus atributos y le agrega los atributos especializados de un empleado Temporal
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import date,datetime
from Clases.Personas import Persona

contrato_valido=("Obra", "Temporada", "Interinato")
class EmpleadoTemp(Persona):
    def __init__(self,*params):
        """
        Constructor de EmpleadoBase. Recibe los datos comunes a todo empleado.
        :param params[0]: Nombre completo del empleado
        :param params[1]: Apellidos del empleado
        :param params[2]: Fecha de nacimiento (date)
        :param params[3]: Correo electrónico
        :param direccion: Dirección del empleado
        :param num_emp: Número de empleado (debe ser único)
        :param telefono: Teléfono de contacto
        :param salario: Salario mensual
        :param puesto: Puesto o cargo del empleado
        :param departamento: Departamento de adscripción
        :param dia_descanso: Día de descanso semanal
        """
        super().__init__(params[0], params[1], params[2], params[3], params[4],
        params[5], params[6], params[7], params[8], params[9],params[10],params[11])
        self.__tipo_contrato = (params[12]
                                if isinstance(params[12], str) and params[12].title() in contrato_valido
                                          else "Obra")
        self.__fecha_inicio_contrato = datetime.strptime(params[13],"%d-%m-%Y").date()
        self.__fecha_fin_contrato = datetime.strptime(params[14],"%d-%m-%Y").date()

    @property
    def tipo_contrato(self) -> str:
        """
        Método para obtener el tipo de contrato del empleado
        :return: El tipo de contrato del empleado
        :rtype: str
        """
        return self.__tipo_contrato

    @tipo_contrato.setter
    def tipo_contrato(self, tipo_contrato: str):
        """
        Método para establecer el tipo de contrato del empleado
        :param tipo_contrato: El tipo de contrato del empleado
        """
        if isinstance(tipo_contrato, str) and tipo_contrato.title() in contrato_valido:
          self.__tipo_contrato = tipo_contrato
        else:
          print("El tipo de contrato no es válido")

    @property
    def fecha_inicio_contrato(self) -> date:
        """
        Método para obtener la fecha de contratación del empleado
        :return: La fecha de contratación del empleado
        :rtype: date
        """
        return self.__fecha_inicio_contrato

    @fecha_inicio_contrato.setter
    def fecha_inicio_contrato(self, fecha_contratacion: str):
        """
        Método para establecer la fecha de contratación del empleado
        :param fecha_contratacion: La fecha de contratación del empleado
        """
        self.__fecha_inicio_contrato = fecha_contratacion

    @property
    def fecha_fin_contrato(self) -> date:
        """
        Método para obtener la fecha de finalización del contrato del empleado
        :return: La fecha de finalización del contrato del empleado
        :rtype: date
        """
        return self.__fecha_fin_contrato

    @fecha_fin_contrato.setter
    def fecha_fin_contrato(self, fecha_fin_contrato: str):
      """
      Método para establecer la fecha de finalización del contrato del empleado
      :param fecha_fin_contrato: La fecha de finalización del contrato del empleado
      """
      self.__fecha_fin_contrato = datetime.strptime(fecha_fin_contrato,"%d-%m-%Y")


    def antiguedad(self, fecha_ref: date = None) -> int:
      """
      Años completos desde la fecha de contratación.
      :param fecha_ref: Fecha de referencia (default hoy)
      :return: Años de antigüedad
      :rtype: int
      """
      ref = fecha_ref or date.today()
      delta = ref - self.__fecha_inicio_contrato
      return delta.days // 365

    def meses_trabajados(self):
      ref = datetime.today()
      meses = ((ref.year - self.fecha_inicio_contrato.year) * 12
              + (ref.month - self.fecha_inicio_contrato.month))
      # Ajuste por día
      if ref.day < self.fecha_inicio_contrato.day:
        meses -= 1
      return max(0, meses)

    def calc_vacaciones(self, dias_ley:int):
      vacaciones=dias_ley*self.meses_trabajados()/((self.antiguedad()+1)*12)
      return round(int(vacaciones))

    def __str__(self):
      return ( f"[Empleado Temporal]\n{super().__str__()}"+
      "\n| Tipo de contrato: " + self.__tipo_contrato +
      "\n| Antigüedad: " + str(self.antiguedad()) + " año(s)"
      "\n| Fecha de inicio del contrato: " + self.__fecha_inicio_contrato.strftime("%d-%m-%Y") +
      "\n| Fecha de fin del contrato: " + self.__fecha_fin_contrato.strftime("%d-%m-%Y"))


    def __iter__(self):
      yield from super().__iter__()
      yield self.__fecha_inicio_contrato.strftime("%d-%m-%Y")
      yield self.__fecha_fin_contrato.strftime("%d-%m-%Y")
      yield self.__tipo_contrato
