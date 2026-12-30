/* Write your T-SQL query statement below */

select product_name ,year ,price 
from Sales s,Product p 
where s.product_id = p.product_id 
