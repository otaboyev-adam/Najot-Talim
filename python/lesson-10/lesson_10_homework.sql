--- puzzle 1

SELECT
	customerid,
	MAX(
		CASE
			WHEN type = 'Cellular' THEN phonenumber
		END
	) AS Cellular,
	MAX(
		CASE
			WHEN type = 'Work' THEN phonenumber
		END
	) AS Work,
	MAX(
		CASE
			WHEN type = 'Home' THEN phonenumber
		END
	) AS Home
FROM phonedirectory
GROUP BY customerid
ORDER BY customerid


--- puzzle 2

SELECT
	workflow
FROM workflowsteps
GROUP BY workflow
HAVING COUNT(workflow) != COUNT(completiondate)


--- puzzle 3

SELECT
	workflow,
	FLOOR(AVG(days_diff)) AS Average_days
FROM(
	SELECT
		workflow,
		executiondate - LAG(executiondate) OVER(PARTITION BY workflow) as days_diff
	FROM processlog
)
GROUP BY workflow


--- puzzle 4

WITH numbered AS (
    SELECT
        stepnumber,
        status,
        ROW_NUMBER() OVER (ORDER BY stepnumber) -
        ROW_NUMBER() OVER (PARTITION BY status ORDER BY stepnumber) AS grp
    FROM groupings
)
SELECT
    MIN(stepnumber) AS min_stepnumber,
    MAX(stepnumber) AS max_stepnumber,
    status,
    COUNT(*) AS consecutive_count
FROM numbered
GROUP BY status, grp
ORDER BY min_stepnumber;