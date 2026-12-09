SELECT occupancy,
	   count(*) AS n_buildings,
	   sum(tiv) AS total_tiv
FROM locations
GROUP BY occupancy;