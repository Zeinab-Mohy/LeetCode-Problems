/* Write your T-SQL query statement below */

select name ,ISNULL(sum(distance),0) as travelled_distance from Users left join Rides 
on  Users.id = Rides.user_id
group by name,Users.id
order by sum(distance) desc , name asc

