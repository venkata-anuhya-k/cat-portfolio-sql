SELECT l.event_id,
       e.peril,
       ROUND(SUM(l.loss), 0) AS total_loss
FROM event_losses AS l
JOIN events AS e ON l.event_id = e.event_id
GROUP BY l.event_id
ORDER BY total_loss DESC
LIMIT 10;