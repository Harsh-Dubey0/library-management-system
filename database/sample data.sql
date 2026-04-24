INSERT INTO books (title, author, category, total_copies, available_copies) VALUES
('Python Programming', 'John Zelle', 'Programming', 5, 5),
('Learning SQL', 'Alan Beaulieu', 'Database', 4, 4),
('Data Science Handbook', 'Jake VanderPlas', 'Data Science', 3, 3),
('Machine Learning Basics', 'Andrew Ng', 'AI', 6, 6),
('Deep Learning', 'Ian Goodfellow', 'AI', 2, 2),
('Clean Code', 'Robert C. Martin', 'Programming', 5, 5),
('Artificial Intelligence', 'Stuart Russell', 'AI', 3, 3),
('Database System Concepts', 'Abraham Silberschatz', 'Database', 4, 4);



INSERT INTO members (name, email, status) VALUES
('Rahul Sharma', 'rahul@gmail.com', 'active'),
('Amit Verma', 'amit@gmail.com', 'active'),
('Priya Singh', 'priya@gmail.com','active'),
('Neha Gupta', 'neha@gmail.com','active'),
('Rohit Kumar', 'rohit@gmail.com','active');


INSERT INTO book_issues (book_id, member_id, issue_date, due_date, return_date) VALUES
(1, 1, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 7 DAY), NULL),
(2, 2, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 7 DAY), NULL),
(3, 3, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 7 DAY), NULL),
(5, 5, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 7 DAY), NULL);

INSERT INTO books (title, author, category, total_copies, available_copies)
VALUES ('New Book', 'Author Name', 'Programming', 5, 5);

update books
set title='Updated Book', author='New Author', category='AI', total_copies=10
where book_id=1;