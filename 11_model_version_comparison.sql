WITH v1 AS (
    SELECT l.loc_id, SUM(l.loss * e.annual_rate) AS aal_v1
    FROM event_losses AS l
    JOIN events AS e ON l.event_id = e.event_id
    GROUP BY l.loc_id
),
v2 AS (
    SELECT l.loc_id, SUM(l.loss * e.annual_rate) AS aal_v2
    FROM event_losses_v2 AS l
    JOIN events AS e ON l.event_id = e.event_id
    GROUP BY l.loc_id
)
SELECT loc.region,
       ROUND(SUM(v1.aal_v1), 0) AS aal_v1,
       ROUND(SUM(v2.aal_v2), 0) AS aal_v2,
       ROUND((SUM(v2.aal_v2) - SUM(v1.aal_v1)) * 100.0 / SUM(v1.aal_v1), 1) AS change_pct
FROM locations AS loc
JOIN v1 ON loc.loc_id = v1.loc_id
JOIN v2 ON loc.loc_id = v2.loc_id
GROUP BY loc.region
ORDER BY ABS(change_pct) DESC;