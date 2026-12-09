WITH aal AS (
    SELECT l.loc_id, SUM(l.loss * e.annual_rate) AS aal
    FROM event_losses AS l
    JOIN events AS e ON l.event_id = e.event_id
    GROUP BY l.loc_id
),
ranked AS (
    SELECT loc.region, loc.loc_id, ROUND(a.aal, 2) AS aal,
           RANK() OVER (PARTITION BY loc.region ORDER BY a.aal DESC) AS rnk
    FROM locations AS loc
    JOIN aal AS a ON loc.loc_id = a.loc_id
)
SELECT *
FROM ranked
WHERE rnk <= 3
ORDER BY region, rnk;