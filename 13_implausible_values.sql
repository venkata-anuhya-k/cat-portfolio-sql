SELECT loc_id, tiv, storeys, year_built
FROM locations
WHERE tiv <= 0
   OR storeys NOT BETWEEN 1 AND 50
   OR year_built > 2026
   OR year_built < 1800;