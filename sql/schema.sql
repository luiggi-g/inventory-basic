create database inventory_db;

create table if not exists products(
	id SERIAL PRIMARY KEY,
	name VARCHAR(120) NOT NULL,
	quantity INT NOT NULL DEFAULT 0,
	price NUMERIC(12,2) NOT NULL DEFAULT 0,
	created_at TIMESTAMP NOT NULL DEFAULT NOW()

);

select * from products

