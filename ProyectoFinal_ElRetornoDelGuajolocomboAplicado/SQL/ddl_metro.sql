-- Proyecto Metro CDMX. 
-- Equipo: El Retorno Del Guajolocombo Aplicado
-- Fecha: 13 de diciembre de 2026
-- Objetivo: Crear las tablas correspondientes para la base de datos del proyecto.

-- Primero se crean las tablas que no dependen de otras.
create table linea (
 numerolinea integer primary key,
 nombre varchar(100) not null unique
);
create table estacion (
 numeroestacion integer primary key,
 jefeestacion varchar(150) not null,
 nombreestacion varchar(100) not null unique,
 horaapertura time not null default '05:00',
 horacierre time not null default '23:59',
 telefono char(10) not null,
 check (horaapertura < horacierre)
);
create table conductor (
 curp char(18) primary key,
 nombre varchar(100) not null,
 paterno varchar(100) not null,
 materno varchar(100) not null,
 sexo char(1) not null check (sexo in ('M','F')),
 salario numeric(10,2) not null check (salario > 0),
 nacimiento date not null,
 estado varchar(100) not null
);
create table servicio (
 idservicio integer primary key,
 nombre varchar(100) not null,
 tipo varchar(100) not null
);

-- Ahora se crean las tablas que contienen llaves foráneas.
create table tren (
 idtren integer primary key,
 numerolinea integer references linea on update cascade on delete restrict,
 marca varchar(100) not null,
 estatus boolean not null default true,
 vagones integer not null check (vagones > 0),
 anofabrica integer not null check (anofabrica >= 1900),
 check (not estatus or numerolinea is not null)
);
create table acceso (
 numeroacceso integer primary key,
 numeroestacion integer not null references estacion on update cascade on delete restrict,
 horaapertura time not null,
 horacierre time not null,
 check (horaapertura < horacierre)
);
create table hangar (
 idhangar integer primary key,
 numeroestacion integer not null references estacion on update cascade on delete restrict
);
create table telefono (
 curp char(18) references conductor on update cascade on delete cascade,
 telefono char(10),
 primary key (curp,telefono)
);
create table pertenecer (
 numerolinea integer references linea on update cascade on delete restrict,
 numeroestacion integer references estacion on update cascade on delete restrict,
 orden integer not null check (orden > 0),
 primary key (numerolinea,numeroestacion),
 unique (numerolinea,orden)
);
create table conectar (
 numeroestacion integer references estacion on update cascade on delete restrict,
 idservicio integer references servicio on update cascade on delete restrict,
 primary key (numeroestacion,idservicio)
);
create table conducir (
 idtren integer references tren on update cascade on delete cascade,
 curp char(18) references conductor on update cascade on delete restrict,
 horainicio time not null,
 horafin time not null,
 fecha date not null,
 turno char(1) not null check (turno in ('M','V','N')),
 primary key (idtren,curp,fecha),
 unique (curp,fecha),
 unique (idtren,fecha,turno),
 check (horainicio < horafin)
);
-- Agregamos reparación y línea histórica para poder hacer las consultas de fechas.
create table reservar (
 idtren integer references tren on update cascade on delete cascade,
 idhangar integer not null references hangar on update cascade on delete restrict,
 fechainicio date,
 fechafin date,
 reparacion boolean not null default false,
 numerolinea integer not null references linea on update cascade on delete restrict,
 primary key (idtren,fechainicio),
 check (fechafin is null or fechafin > fechainicio)
);
