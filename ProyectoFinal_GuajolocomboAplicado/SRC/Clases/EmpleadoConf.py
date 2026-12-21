# Programa: EmpleadoConf
# Objetivo: Superclase que agrupa los atributos de la clase Personas, hereda
#           todos sus atributos y le agrega los atributos especializados de un empleado de confianza
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import date,datetime
from Clases.Personas import Persona

niveles_validos = ("Junior", "Senior", "Directivo")
jornadas_validas = ("Completa", "Medio Tiempo")

class EmpleadoConf(Persona):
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
    self.__fecha_contratacion = datetime.strptime(params[12],"%d-%m-%Y").date()
    self.__nivel_confianza = (params[13] if isinstance(params[13], str) and params[13].title() in niveles_validos
                              else "Junior")
    self.__jornada = (params[14]
                      if isinstance(params[14], str) and params[14].title() in jornadas_validas
                      else "Completa")
  @property
  def fecha_contratacion(self) -> date:
    """
    Método para obtener la fecha de contratación del empleado
    :return: La fecha de contratación del empleado
    :rtype: date
    """
    return self.__fecha_contratacion

  @fecha_contratacion.setter
  def fecha_contratacion(self, fecha_contratacion: date):
    """
    Método para establecer la fecha de contratación del empleado
    :param fecha_contratacion: La fecha de contratación del empleado
    """
    self.__fecha_contratacion = fecha_contratacion

  @property
  def nivel_confianza(self) -> str:
    """
    Método para obtener el nivel de confianza del empleado
    :return: El nivel de confianza del empleado
    :rtype: str
    """
    return self.__nivel_confianza

  @nivel_confianza.setter
  def nivel_confianza(self, nivel_confianza: str):
    """
    Método para establecer el nivel de confianza del empleado
    :param nivel_confianza: El nivel de confianza del empleado
    """
    if isinstance(nivel_confianza, str) and nivel_confianza.title() in niveles_validos:
      self.__nivel_confianza = nivel_confianza
    else:
      print("El nivel no es válido. Se definió el nivel: Junior")
      self.__nivel_confianza = "Junior"

  @property
  def jornada(self) -> str:
    """
    Método para obtener la jornada del empleado
    :return: La jornada del empleado
    :rtype: str
    """
    return self.__jornada

  @jornada.setter
  def jornada(self, jornada: str):
    """
    Método para establecer la jornada del empleado
    :param jornada: La jornada del empleado
    """
    if isinstance(jornada, str) and jornada.title() in jornadas_validas:
      self.__jornada = jornada
    else:
      print("La jornada no es válida. Se definió la jornada: Completa")
      self.__jornada = "Completa"

  def antiguedad(self, fecha_ref: date = None) -> int:
    """
    Años completos desde la fecha de contratación.
    :param fecha_ref: Fecha de referencia (default hoy)
    :return: Años de antigüedad
    :rtype: int
    """
    ref = fecha_ref or date.today()
    delta = ref - self.__fecha_contratacion
    return delta.days // 365

  def __str__(self):
    return (
    f"[Empleado de Confianza]\n{super().__str__()}"
    + "\n| Contratación: " + self.__fecha_contratacion.strftime("%d-%m-%Y")
    + "\n| Antigüedad: " + str(self.antiguedad()) + " año(s)"
    + "\n| Nivel de confianza: " + self.__nivel_confianza
    + "\n| Jornada: " + self.__jornada)
  def __iter__(self):
    yield from super().__iter__()
    yield self.__fecha_contratacion.strftime("%d-%m-%Y")
    yield self.__nivel_confianza
    yield self.__jornada

