# Programa: EmpleadoSin
# Objetivo: Superclase que agrupa los atributos de la clase Personas, hereda
#           todos sus atributos y le agrega los atributos especializados de un empleado sindicalizado
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import date,datetime
from Clases.Personas import Persona

class EmpleadoSin(Persona):
    def __init__(self,*params):
      """
      Constructor de EmpleadoBase. Recibe los datos comunes a todo empleado.
      :param nombre: Nombre completo del empleado
      :param apellidos: Apellidos del empleado
      :param nacimiento: Fecha de nacimiento (date)
      :param mail: Correo electrónico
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
      self.__sindicato = params[13]
    @property
    def fecha_contratacion(self) -> date:
      return self.__fecha_contratacion

    @property
    def sindicato(self) -> str:
      return self.__sindicato

    @sindicato.setter
    def sindicato(self,sindicato):
      self.__sindicato = sindicato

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
      return (f"[Empeleado Sindicalizado]\n{super().__str__()}"+
              "\n| Contratación: "+self.__fecha_contratacion.strftime("%d-%m-%Y")+
              "\n| Antigüedad: "+str(self.antiguedad())+" año(s)"+
              "\n| Sindicato: "+self.__sindicato)

    def __iter__(self):
      yield from super().__iter__()
      yield self.__fecha_contratacion.strftime("%d-%m-%Y")
      yield self.__sindicato

