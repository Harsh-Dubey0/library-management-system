CREATE DATABASE library_db;

USE library_db;

create table books(
book_id int auto_increment primary key,
title varchar(100) not null,
author varchar(100) not null,
category varchar(50) not null,
total_copies int not null,
available_copies  int not null
);


create table members (
members_id int auto_increment primary key,
name varchar(100) not null,
email varchar(100) not null,
join_date Date not null default(current_date()),
status enum ("active","inactive") default"active"
);


create table  book_issues(
issue_id int auto_increment primary key,
book_id int not null,
member_id int not null,
issue_date Date not null default(current_date()),
due_date date not null,
return_date date,

foreign key (book_id) references books(book_id),
foreign key(member_id) references members(members_id)
);


