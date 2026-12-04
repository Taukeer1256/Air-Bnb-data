-- PostgreSQL: import processed CSVs into tables named listings, calendar, reviews, hosts, dates, locations with matching headers and appropriate types.
-- Q1
SELECT city, count(*) FROM listings GROUP BY city;

-- Q2
SELECT city,currency,avg(price) FROM listings GROUP BY city,currency;

-- Q3
SELECT city,room_type,count(*) FROM listings GROUP BY 1,2;

-- Q4
SELECT city,neighborhood,avg(price) FROM listings GROUP BY 1,2;

-- Q5
SELECT city, percentile_cont(0.5) WITHIN GROUP (ORDER BY price) FROM listings GROUP BY 1;

-- Q6
SELECT city,count(DISTINCT host_key) FROM listings GROUP BY 1;

-- Q7
SELECT host_key,count(*) FROM listings GROUP BY 1 ORDER BY 2 DESC;

-- Q8
SELECT city,avg(rating) FROM listings GROUP BY 1;

-- Q9
SELECT city,count(*) FROM listings WHERE price IS NULL GROUP BY 1;

-- Q10
SELECT city,avg(availability_365) FROM listings GROUP BY 1;

-- Q11
SELECT l.city,avg(c.available_flag) FROM calendar c JOIN listings l USING(listing_key) GROUP BY 1;

-- Q12
SELECT l.city,date_trunc('month',c.date),avg(c.calendar_price) FROM calendar c JOIN listings l USING(listing_key) GROUP BY 1,2;

-- Q13
SELECT l.city,date_trunc('month',r.date),count(*) FROM reviews r JOIN listings l USING(listing_key) GROUP BY 1,2;

-- Q14
SELECT l.city,h.superhost,count(*) FROM listings l JOIN hosts h USING(host_key) GROUP BY 1,2;

-- Q15
SELECT city,room_type,avg(price/nullif(accommodates,0)) FROM listings GROUP BY 1,2;

-- Q16
WITH a AS (SELECT city,neighborhood,count(*) n FROM listings GROUP BY 1,2) SELECT *,dense_rank() OVER(PARTITION BY city ORDER BY n DESC) FROM a;

-- Q17
SELECT city,neighborhood,count(*)*1.0/sum(count(*)) OVER(PARTITION BY city) FROM listings GROUP BY 1,2;

-- Q18
SELECT l.city,extract(isodow FROM c.date),avg(c.calendar_price) FROM calendar c JOIN listings l USING(listing_key) GROUP BY 1,2;

-- Q19
SELECT city,sum(price*365*0.5) FROM listings GROUP BY 1;

-- Q20
SELECT listing_key,date,count(*) FROM calendar GROUP BY 1,2 HAVING count(*)>1;

-- Q21
SELECT c.* FROM calendar c LEFT JOIN listings l USING(listing_key) WHERE l.listing_key IS NULL;

-- Q22
SELECT city,room_type,stddev_pop(price) FROM listings GROUP BY 1,2;