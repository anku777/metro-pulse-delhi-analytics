-- Total Revenue
SELECT SUM(Fare) FROM metro_data;

-- Top 5 Routes
SELECT From_Station, To_Station, SUM(Passengers)
FROM metro_data
GROUP BY From_Station, To_Station
ORDER BY SUM(Passengers) DESC
LIMIT 5;

-- Ticket Type Usage
SELECT Ticket_Type, COUNT(*)
FROM metro_data
GROUP BY Ticket_Type;