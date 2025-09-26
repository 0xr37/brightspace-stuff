--DDL
drop table if exists student;
drop table if exists program;


create table program (
  prog_code TEXT primary key, 
  prog_name TEXT, 
  prog_coord TEXT
);

create table student (
  stud_number TEXT primary key,
  stud_name TEXT,
  stud_email TEXT,
  prog_code TEXT,
  foreign key (prog_code) references program (prog_code)
);

insert into program values (
  'TU856',
  'Computer Science',
  'Damian Bourke'
);

insert into student values (
  'C12345',
  'John',
  'john@mytudublin.ie',
  'TU856'
);

--DML 
select * from student;
select * from program;