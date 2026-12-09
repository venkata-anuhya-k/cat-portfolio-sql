WITH flood_aal AS (
    SELECT l.loc_id, SUM(l.loss * e.annual_rate) AS aal
    FROM event_losses AS l
    JOIN events AS e ON l.event_id = e.event_id
    WHERE e.peril = 'Flood'
    GROUP BY l.loc_id
)
SELECT loc.basement,
       COUNT(*) AS buildings,
       ROUND(1000.0 * SUM(COALESCE(f.aal, 0)) / SUM(loc.tiv), 3) AS loss_rate_permille
FROM locations AS loc
LEFT JOIN flood_aal AS f ON loc.loc_id = f.loc_id
GROUP BY loc.basement;