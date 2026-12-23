CREATE TABLE employees(
  id INT PRIMARY KEY,
  first_name VARCHAR(30),
  last_name VARCHAR(30),
  email VARCHAR(30),
  department VARCHAR(30),
  salary DECIMAL(10, 2)
)


CREATE TABLE yanvar(
	id INT,
	name VARCHAR(30),
	message VARCHAR(10000)
)


SELECT * FROM yanvar

drop table yanvar