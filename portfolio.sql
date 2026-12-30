CREATE SCHEMA portfolio;
CREATE TABLE portfolio.donors (id integer PRIMARY KEY, blood_group text NOT NULL, latitude double precision NOT NULL, longitude double precision NOT NULL);
INSERT INTO portfolio.donors VALUES (1,'A+',22.75,75.87),(2,'B+',22.76,75.90),(3,'O+',22.68,75.82),(4,'A+',23.35,75.88);
