SELECT loc_id, 
		count(*)
FROM locations
GROUP BY loc_id
HAVING count(*) > 1;
