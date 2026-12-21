-- Proyecto Metro CDMX. 
-- Equipo: El Retorno Del Guajolocombo Aplicado
-- Fecha: 13 de diciembre de 2026
-- OBjetivo: Poner en práctica lo aprendido en lo que respecta a bases de datos en un contexto de paro.

-- a) Contamos las estaciones de cada línea, no todas las estaciones juntas.
select l.nombre, count(p.numeroestacion) as totalestaciones
from linea l join pertenecer p on l.numerolinea = p.numerolinea
group by l.numerolinea,l.nombre
order by l.numerolinea;

-- b) Buscamos el turno de la mañana del tercer trimestre.
select distinct c.*
from conductor c join conducir d on c.curp = d.curp
where d.horainicio = time '06:00' and d.horafin = time '13:00'
      and extract('year' from d.fecha) = 2025
      and extract('quarter' from d.fecha) = 3;

-- c) La reservación nos dice cuándo entró a reparación y a qué hangar.
select t.*,r.idhangar,r.fechainicio
from tren t join reservar r on t.idtren = r.idtren
where r.reparacion = true and r.fechainicio = date '2025-12-07';

-- d) Sacamos la edad y usamos mod para quedarnos con las líneas pares.
-- A y B tienen claves 10 y 11, pero no son líneas de número par o impar.
select distinct c.*
from conductor c join conducir d on c.curp = d.curp
     join tren t on d.idtren = t.idtren
where extract('year' from age(date '2026-12-12',c.nacimiento)) > 35
      and extract('year' from age(date '2026-12-12',c.nacimiento)) < 60
      and mod(t.numerolinea,2) = 0 and t.numerolinea not in (10,11);

-- e) Basta con que uno de los accesos tenga un horario diferente.
select distinct e.*
from estacion e join acceso a on e.numeroestacion = a.numeroestacion
where e.horaapertura <> a.horaapertura or e.horacierre <> a.horacierre;

-- f) Revisamos el último tren que condujo cada conductora y que siga en reparación.
-- También comprobamos que no esté conduciendo en la fecha de corte.
select distinct c.*
from conductor c join conducir d on c.curp = d.curp
     join tren t on d.idtren = t.idtren
where c.sexo = 'F' and c.salario between 12000 and 15500
      and t.estatus = false
      and d.fecha = (select max(fecha) from conducir where curp = c.curp)
      and c.curp not in (select curp from conducir where fecha = date '2026-12-12');

-- g) Solo sumamos los días de reparación dentro del semestre.
-- La fecha final no cuenta porque es cuando sale del hangar.
select t.idtren,r.numerolinea,
       sum(least(coalesce(r.fechafin,date '2025-07-01'),date '2025-07-01')
           - greatest(r.fechainicio,date '2025-01-01')) as dias
from tren t join reservar r on t.idtren = r.idtren
where r.reparacion = true and mod(r.numerolinea,2) = 1
      and r.numerolinea not in (10,11)
      and r.fechainicio < date '2025-07-01'
      and (r.fechafin is null or r.fechafin > date '2025-01-01')
group by t.idtren,r.numerolinea
order by r.numerolinea,t.idtren;

-- h) Con left join encontramos a los que nunca tienen asignación.
select c.*
from conductor c left join conducir d on c.curp = d.curp
where d.curp is null and c.paterno = 'ALONSO';

-- i) Pasamos por conectar para llegar al servicio.
select e.numeroestacion,e.nombreestacion,s.nombre,s.tipo
from estacion e join conectar c on e.numeroestacion = c.numeroestacion
     join servicio s on c.idservicio = s.idservicio
order by e.nombreestacion;

-- j) Los trimestres impares son el primero y el tercero.
select t.idtren,t.marca,r.*
from tren t join reservar r on t.idtren = r.idtren
where t.marca = 'Bombardier' and extract('year' from r.fechainicio) = 2024
      and extract('quarter' from r.fechainicio) in (1,3);

-- k) Debe tener turno V y no aparecer en ningún otro turno.
select distinct c.*
from conductor c join conducir d on c.curp = d.curp
where c.sexo = 'F' and extract('year' from age(date '2026-12-12',c.nacimiento)) between 35 and 45
      and d.turno = 'V'
      and c.curp not in (select curp from conducir where turno <> 'V');

-- l) Agrupamos por los tres datos que pide el ejercicio.
select l.nombre,t.marca,t.estatus,count(*) as totaltrenes
from tren t left join linea l on t.numerolinea = l.numerolinea
group by l.nombre,t.marca,t.estatus
order by l.nombre,t.marca,t.estatus;

-- m) Primero encontramos los hangares en estaciones pares.
select e.numeroestacion,e.nombreestacion,h.idhangar,r.idtren,r.fechainicio,r.fechafin,r.reparacion
from estacion e join hangar h on e.numeroestacion = h.numeroestacion
     join reservar r on h.idhangar = r.idhangar
where mod(e.numeroestacion,2) = 0
order by h.idhangar,r.idtren,r.fechainicio;

-- n) Si no hubo coincidencia, el hangar queda nulo.
select e.*
from estacion e left join hangar h on e.numeroestacion = h.numeroestacion
where h.idhangar is null;

-- o) Contamos por estado y sexo, después de filtrar la edad.
select estado,sexo,count(*) as totalconductores
from conductor
where extract('year' from age(date '2026-12-12',nacimiento)) > 38
group by estado,sexo
order by estado,sexo;

-- p) Con in basta con que tenga uno de los dos turnos.
select distinct c.*
from conductor c join conducir d on c.curp = d.curp
     join tren t on d.idtren = t.idtren
where extract('year' from age(date '2026-12-12',c.nacimiento)) between 25 and 45
      and t.marca = 'CAF' and d.turno in ('M','N');

-- q) El porcentaje a ambos lados busca la cadena en cualquier posición.
select *
from conductor
where upper(nombre || ' ' || paterno || ' ' || materno) like '%SIMÓN%'
      and salario < (select avg(salario) from conductor);

-- r) Aquí solo necesitamos una tabla.
select * from tren
where vagones = 10 and marca = 'Alstom';

-- s) Quitamos duplicados porque un conductor puede salir muchas veces.
select distinct c.*
from conductor c join conducir d on c.curp = d.curp
     join tren t on d.idtren = t.idtren
where t.anofabrica > 2020;

-- t) Tomamos la primera letra del apellido.
select * from conductor
where substring(upper(paterno),1,1) in ('A','D','G','J','L','P','R');

-- u) Una reparación sigue abierta en esa fecha si todavía no había terminado.
select distinct t.*
from tren t join reservar r on t.idtren = r.idtren
where r.reparacion = true and r.fechainicio <= date '2025-10-31'
      and (r.fechafin is null or r.fechafin > date '2025-10-31');

-- v) Cada periodo marcado como reparación cuenta una vez.
select t.marca,count(r.fechainicio) as totalreparaciones
from tren t left join reservar r on t.idtren = r.idtren and r.reparacion = true
group by t.marca
order by t.marca;

-- w) Aumentamos el salario y mostramos las filas que cambiaron.
update conductor
set salario = salario * 1.15
where extract('year' from age(date '2026-12-12',nacimiento)) between 35 and 45
returning *;

-- x) Al borrar el tren también se borran sus reservaciones y asignaciones.
delete from tren
where marca = 'Bombardier' and 2026 - anofabrica > 35
returning *;

-- y) Agregamos diez trenes a cada línea. También les damos un hangar.
begin;
insert into tren (idtren,numerolinea,marca,estatus,vagones,anofabrica) values
(1001,1,'CAF',true,9,2025),
(1002,1,'CAF',true,9,2025),
(1003,1,'CAF',true,9,2025),
(1004,1,'CAF',true,9,2025),
(1005,1,'CAF',true,9,2025),
(1006,1,'CAF',true,9,2025),
(1007,1,'CAF',true,9,2025),
(1008,1,'CAF',true,9,2025),
(1009,1,'CAF',true,9,2025),
(1010,1,'CAF',true,9,2025),
(1011,3,'CAF',true,9,2025),
(1012,3,'CAF',true,9,2025),
(1013,3,'CAF',true,9,2025),
(1014,3,'CAF',true,9,2025),
(1015,3,'CAF',true,9,2025),
(1016,3,'CAF',true,9,2025),
(1017,3,'CAF',true,9,2025),
(1018,3,'CAF',true,9,2025),
(1019,3,'CAF',true,9,2025),
(1020,3,'CAF',true,9,2025)
returning *;
insert into reservar (idtren,idhangar,fechainicio,fechafin,reparacion,numerolinea) values
(1001,1,'2026-12-12',null,false,1),
(1002,1,'2026-12-12',null,false,1),
(1003,1,'2026-12-12',null,false,1),
(1004,1,'2026-12-12',null,false,1),
(1005,1,'2026-12-12',null,false,1),
(1006,1,'2026-12-12',null,false,1),
(1007,1,'2026-12-12',null,false,1),
(1008,1,'2026-12-12',null,false,1),
(1009,1,'2026-12-12',null,false,1),
(1010,1,'2026-12-12',null,false,1),
(1011,2,'2026-12-12',null,false,3),
(1012,2,'2026-12-12',null,false,3),
(1013,2,'2026-12-12',null,false,3),
(1014,2,'2026-12-12',null,false,3),
(1015,2,'2026-12-12',null,false,3),
(1016,2,'2026-12-12',null,false,3),
(1017,2,'2026-12-12',null,false,3),
(1018,2,'2026-12-12',null,false,3),
(1019,2,'2026-12-12',null,false,3),
(1020,2,'2026-12-12',null,false,3);
commit;
select * from tren where idtren between 1001 and 1020;
