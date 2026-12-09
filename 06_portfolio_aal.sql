SELECT ROUND(SUM(l.loss * e.annual_rate), 2) AS portfolio_aal
FROM event_losses AS l
JOIN events AS e ON l.event_id = e.event_id;