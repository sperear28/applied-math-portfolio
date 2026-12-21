-- Ejecutar antes de los incisos que modifican los datos.
select l.nombre,count(t.idtren) as trenes
from linea l left join tren t on l.numerolinea=t.numerolinea
group by l.numerolinea,l.nombre order by l.numerolinea;
select count(*) as conductores from conductor;
select count(*) as estaciones from estacion;
select e.numeroestacion,count(a.numeroacceso) as accesos
from estacion e left join acceso a on e.numeroestacion=a.numeroestacion
group by e.numeroestacion having count(a.numeroacceso) not between 4 and 6;
-- Las consultas de abajo deben quedar vacías.
select e.* from estacion e left join pertenecer p on e.numeroestacion=p.numeroestacion where p.numeroestacion is null;
select t.* from tren t left join reservar r on t.idtren=r.idtren and r.fechafin is null where r.idtren is null;
select a.* from acceso a join estacion e on a.numeroestacion=e.numeroestacion where a.horaapertura < e.horaapertura or a.horacierre > e.horacierre;
select t.idtren from tren t join reservar r on t.idtren=r.idtren where r.fechafin is null and t.estatus=r.reparacion;
select a.idtren,a.fechainicio,b.fechainicio from reservar a join reservar b on a.idtren=b.idtren and a.fechainicio < b.fechainicio where a.fechafin is null or a.fechafin > b.fechainicio;

