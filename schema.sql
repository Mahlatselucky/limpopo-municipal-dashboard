DROP TABLE IF EXISTS debtors, audit_opinions, spending, municipalities;

CREATE TABLE municipalities (
  code VARCHAR(10) PRIMARY KEY,
  name VARCHAR(60) NOT NULL UNIQUE
);
CREATE TABLE debtors (
  code VARCHAR(10), fin_year INT, breakdown VARCHAR(20), item VARCHAR(150),
  total BIGINT,
  days_0_30 BIGINT, days_31_60 BIGINT, days_61_90 BIGINT, days_91_120 BIGINT,
  days_121_150 BIGINT, days_151_180 BIGINT, days_181_365 BIGINT, over_1_year BIGINT,
  PRIMARY KEY (code, fin_year, breakdown, item),
  FOREIGN KEY (code) REFERENCES municipalities(code)
);
CREATE TABLE audit_opinions (
  code VARCHAR(10), fin_year INT, opinion VARCHAR(100),
  PRIMARY KEY (code, fin_year),
  FOREIGN KEY (code) REFERENCES municipalities(code)
);
CREATE TABLE spending (
  code VARCHAR(10), fin_year INT, item VARCHAR(100), amount BIGINT,
  PRIMARY KEY (code, fin_year, item),
  FOREIGN KEY (code) REFERENCES municipalities(code)
);
