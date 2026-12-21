# Programa: Persona.py
# Objetivo: Clase que modela a una Persona. Se incluyen funciones
#           para el manejo de fechas
# Autor: Guajolocombo Aplicado
# Fecha: 29/05/2026
from datetime import date, datetime
from validate_email import validate_email
class Persona:
    # Definición de múltiples constructores
    def __init__(self, *params):
        """
        Constructor único que permite definir diferentes tipos
        de constructor
        :param params: Lista de parámetros del los diferentes constructores
        """
        if len(params) == 0:  # Constructor por omisión
            self.__tipo_emp= "Sindicalizado"
            self.__nombre = "Teodora Vicenta"
            self.__apellidos = "de la Purísma Concepción de la Inmaculada Trinidad Villavicencio, Duquesa de Ahora verás, Marquesa del \"juju\" (Niña de la Condesa)"
            self.__nacimiento = date(2007, 10, 31)
            self.__direccion = "Pueblito de la Chingada, Puebla"
            self.__num_emp = "69"
            self.__mail = "chichi@gmail.com"
            self.__telefono = "5569696767"
            self.__salario = 9582.47
            self.__puesto = "C.E.O"
            self.__departamento = "Recursos Humanos"
            self.__dia_descanso = "Domingo" # Por que va por su perfumito carísimo de París
        elif len(params) == 12:  # Constructor por parámetros
            self.__tipo_emp = params[0]
            self.__nombre = ''.join(e for e in params[1] if e.isalpha() or e.isspace()) #Esta validación permite eliminar carácteres especiales
            self.__apellidos = ''.join(e for e in params[2] if e.isalpha() or e.isspace()) #Esta validación permite eliminar carácteres especiales
            self.__nacimiento = datetime.strptime(params[3],"%d-%m-%Y").date()
            self.__direccion = params[4]
            try:
                self.__num_emp = int(params[5])
            except ValueError:
                while True:
                    try:
                        self.__num_enp = input("Ingrese un número de empleado válido: ")
                        break
                    except ValueError:
                        print("Número inválido, intente otro")
            self.__mail = params[6] if validate_email(params[6]) else "correo@dominio.com" #Validación del correo electrónico
            self.__telefono = ''.join(e for e in params[7] if e.isalnum() or e.isspace()) #Esta validación permite eliminar carácteres especiales
            # Esta función nos ayuda a eliminar caractéres especiales del número de teléfono
            try:
                if float(params[8]) >= 0:
                    self.__salario = float(params[8])
                else:
                    self.__salario = 9582.47
            except ValueError:
                while True:
                    try:
                        self.__salario=float(input("Valor inválido, un valor válido"))
                        break
                    except ValueError:
                        print("Dato inválido")
            self.__puesto = params[9]
            self.__departamento = params[10]
            self.__dia_descanso = params[11]

    # Agregar getter y setter
    @property
    def tipo_emp(self) -> str:
        """
        Método para obtener el tipo de empleado
        :return: str
        """
        return self.__tipo_emp
    @tipo_emp.setter
    def tipo_emp(self, tipo:str):
        """
        Método para modificar el tipo de empleado
        :param tipo:
        :return:
        """
        self.__tipo_emp=tipo

    @property
    def nombre(self) -> str:
        """
        Metodo para obtener el nombre del empleado
        :return: El nombre del empleado
        :rtype: str
        """
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str):
        """
        Metodo para establecer el valor del nombre del empleado
        :param nombre: El nombre del empleado
        """
        self.__nombre = nombre

    @property
    def apellidos(self) -> str:
        """
        Metodo para obtener los apellidos del empleado
        :return: Los apellidos del empleado
        :rtype: str
        """
        return self.__apellidos

    @apellidos.setter
    def apellidos(self, apellidos: str):
        """
        Metodo para establecer los apellidos del empleado
        :param apellidos: Los apellidos del empleado
        """
        self.__apellidos = apellidos

    @property
    def nacimiento(self) -> date:
        """
        Método para obtener la fecha de nacimiento del empleado
        :return: La fecha de nacimiento del empleado
        :rtype: date
        """
        return self.__nacimiento

    @nacimiento.setter
    def nacimiento(self, nacimiento: date):
        """
        Metodo para establecer la fecha de nacimiento del empleado
        :param nacimiento: La fecha de nacimiento del empleado
        """
        self.__nacimiento = nacimiento

    @property
    def direccion(self) -> str:
        """
        Metodo para obtener la dirección del empleado
        :return: La dirección del empleado
        :rtype: str
        """
        return self.__direccion

    @direccion.setter
    def direccion(self, direccion: str):
        """
        Metodo para establecer la dirección del empleado
        :param: La dirección del empleado
        """
        self.__direccion = direccion

    @property
    def mail(self) -> str:
        """
        Metodo para obtener el mail del empleado
        :return: El correo electrónico del empleado
        :rtype: str
        """
        return self.__mail

    @mail.setter
    def mail(self, mail: str):
        """
        Metodo para definir un mail válido
        :param mail: El correo electrónico del empleado
        """
        if validate_email(mail):  # Si devuelve True el correo es ok
            self.__mail = mail
        else:  # El correo no es válido, se define un correo genérico
            print("El correo no es válido"
                  "Se definió el correo: correo@dominio.com")
            self.__mail = "correo@dominio.com"

    @property
    def num_emp(self) -> int:
        """
        Método para obtener el número del empleado
        :return: El número de empleado
        :rtype: int
        """
        return int(self.__num_emp)

    @num_emp.setter
    def num_emp(self, num_emp: int):
        """
        Metodo para establecer el número del empleado
        :param: El número de empleado
        """
        self.__num_emp = num_emp

    @property
    def telefono(self) -> str:
        """
        Método para obtener el teléfono del empleado
        :return: El teléfono del empleado
        :rtype: str
        """
        return self.__telefono

    @telefono.setter
    def telefono(self, telefono: str):
        """
        Método para establecer el teléfono del empleado
        :param: El teléfono del empleado
        """
        self.__telefono = telefono

    @property
    def salario(self) -> float:
        """
        Método para obtener el salario del empleado
        :return: El salario del empleado
        :rtype: float
        """
        return self.__salario

    @salario.setter
    def salario(self, salario: float):
        """
        Método para establecer el salario del empleado
        :param: El salario del empleado
        """
        self.__salario = salario

    @property
    def puesto(self) -> str:
        """
        Metodo para obtener el puesto del empleado
        :return: El puesto del empleado
        :rtype: str
        """
        return self.__puesto

    @puesto.setter
    def puesto(self, puesto: str):
        """
        Método para establecer el puesto del empleado
        :param: El puesto del empleado
        """
        self.__puesto = puesto

    @property
    def departamento(self) -> str:
        """
        Método para obtener el departamento del empleado
        :return: El departamento del empleado
        :rtype: str
        """
        return self.__departamento

    @departamento.setter
    def departamento(self, departamento: str):
        """
        Método para establecer el departamento del empleado
        :param: El departamento del empleado
        """
        self.__departamento = departamento

    @property
    def dia_descanso(self) -> str:
        """
        Método para obtener el día de descanso del empleado
        :return: El día de descanso del empleado
        :rtype: str
        """
        return self.__dia_descanso

    @dia_descanso.setter
    def dia_descanso(self, dia_descanso: str):
        """
        Método para establecer el día de descanso del empleado
        :param: El día de descanso del empleado
        """
        self.__dia_descanso = dia_descanso

    def edad(self) -> int:
        """
        Metodo para calcular la edad del empleado
        :return: La edad del empleado en años
        :rtype: int
        """
        hoy = date.today()
        diferencia = hoy - self.__nacimiento
        edad = diferencia.days // 365
        return edad

    # Definir un metodo para imprimir el objeto Persona
    def __str__(self) -> str:
        """
        Metodo que permite definir al empleado en formato cadena
        :return: El empleado en formato de impresión
        :rtype: str
        """
        # Esto depende la especificación del problema
        return ("| Nombre: "+self.__nombre+" "+self.__apellidos+
               "\n| Nacimiento: "+str(self.__nacimiento.strftime("%d-%m-%Y"))+
               " | Edad: "+str(self.edad())+
               "\n| Dirección: "+self.__direccion+
               " | Número de empleado: "+str(self.__num_emp)+
               "\n| Mail: "+self.__mail+
               " | Telefono: "+self.__telefono+
               "\n| Salario: "+"$"+str(self.__salario)+
               " | Puesto: "+self.__puesto+
               "\n| Departamento: "+self.__departamento+
               " | Dia de descanso: "+self.__dia_descanso)

    # Estos métodos se tienen que agregar cuando se trabajan con objetos en los Conjuntos
    def __llave(self) -> tuple:
        """
        Metodo privado que permite definir una llave a través de los atributos del objeto
        :return: Una tupla con los atributos del objeto.
        :rtype: tuple
        """
        return self.__nombre, self.__apellidos, self.__nacimiento, self.__mail

    def __hash__(self) -> int:
        """
        Metodo que internamente llama la función hash() para obtener el valor hash del objeto.
        Se utilizan generalmente para una comparación más rápida entre los dos objetos,
        ya que los valores hash se comparan directamente en lugar de comparar el valor de
        cada objeto.
        :return: Un valor entero que corresponde al valor hash del objeto
        :rtype: int
        """
        return hash(self.__llave())

    def __eq__(self, otra) -> bool:
        """
        Metodo que permite definir el criterio de igualdad para dos objetos
        :param otra: La Persona con la que se va a realizar la comparación
        :return: True si las Personas son iguales, False en caso contrario
        :rtype: bool
        """
        if isinstance(otra, Persona):
            return self.__llave() == otra.__llave()
        else:
            return False

    # Estos métodos se definen cuando se desea que los objetos se guarden en un archivo
    def __iter__(self):
        """
        Metodo que devuelve una representación iterable de un objeto
        :return: La representación en formato Lista de las Personas
        :rtype: iterable
        """
        return iter([self.__tipo_emp,self.__nombre, self.__apellidos,
                     str(self.__nacimiento.strftime("%d-%m-%Y")),self.__direccion,
                     self.__num_emp, self.__mail, self.__telefono,
                     self.__salario, self.__puesto,
                     self.__departamento, self.__dia_descanso])