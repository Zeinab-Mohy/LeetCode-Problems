/* Write your T-SQL query statement below */

select e.name as Employee  from employee e , employee s
where e.managerId = s.id and e.salary > s.salary 

