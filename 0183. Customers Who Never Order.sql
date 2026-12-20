/* Write your T-SQL query statement below */

 
select name as Customers from customers
where id not in(select c.id from customers c,orders o
where c.id = customerId )
