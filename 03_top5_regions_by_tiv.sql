SELECT region,
	   count(*) AS n_buildings,
	   sum(tiv) AS total_tiv
FROM locations
GROUP BY region
ORDER BY total_tiv DESC
LIMIT 5;
