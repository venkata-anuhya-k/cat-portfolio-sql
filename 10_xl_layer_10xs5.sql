WITH ev AS (
    SELECT l.event_id, e.annual_rate, SUM(l.loss) AS event_loss
    FROM event_losses AS l
    JOIN events AS e ON l.event_id = e.event_id
    GROUP BY l.event_id, e.annual_rate
)
SELECT ROUND(SUM(MIN(MAX(event_loss - 5000000, 0), 10000000) * annual_rate), 2) AS layer_eal
FROM ev;