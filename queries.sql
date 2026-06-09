
SELECT * FROM tasks WHERE user_id = 1;


SELECT * FROM tasks 
WHERE status_id = (SELECT id FROM status WHERE name = 'new');


UPDATE tasks 
SET status_id = (SELECT id FROM status WHERE name = 'in progress') 
WHERE id = 5;


SELECT * FROM users 
WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks WHERE user_id IS NOT NULL);


INSERT INTO tasks (title, description, status_id, user_id) 
VALUES ('New Test Task', 'Description of test task', 1, 3);


SELECT * FROM tasks 
WHERE status_id != (SELECT id FROM status WHERE name = 'completed');

-- 7. Видалити конкретне завдання за його id
DELETE FROM tasks WHERE id = 10;


SELECT * FROM users WHERE email LIKE 'a%';


UPDATE users SET fullname = 'Нове Ім''я Користувача' WHERE id = 2;


SELECT s.name, COUNT(t.id) as task_count
FROM status s
LEFT JOIN tasks t ON s.id = t.status_id
GROUP BY s.name;

SELECT t.*, u.email 
FROM tasks t
JOIN users u ON t.user_id = u.id
WHERE u.email LIKE '%@example.com';


SELECT * FROM tasks WHERE description IS NULL OR description = '';


SELECT u.fullname, t.title, s.name as status_name
FROM users u
INNER JOIN tasks t ON u.id = t.user_id
INNER JOIN status s ON t.status_id = s.id
WHERE s.name = 'in progress';


SELECT u.id, u.fullname, COUNT(t.id) as total_tasks
FROM users u
LEFT JOIN tasks t ON u.id = t.user_id
GROUP BY u.id, u.fullname;
