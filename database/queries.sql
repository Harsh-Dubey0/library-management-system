SELECT * FROM books;
SELECT * FROM members;
SELECT * FROM book_issues;


select sum(available_copies) as Total_books
from books;


##low stock
select * from books where available_copies <=3;


## category 
select category, count(*) as total_books
from books group by category;


##book issue

select m.name,b.title,bi.issue_date,bi.due_date
from book_issues bi
join members m on bi.member_id=m.members_id
join books b on bi.book_id=b.book_id;


##books overdue date book

select m.name,b.title,bi.due_date
from book_issues bi
join members m on bi.member_id=m.members_id
join books b on bi.book_id=b.book_id
where bi.return_date is null and bi.due_date < current_date();



## top 5  books issues
select b.title, count(bi.issue_id) as issue_count
from book_issues bi
join books b on bi.book_id=b.book_id
group by b.title 
order by issue_count desc limit 5;


## total issued book 

select count(*) issue_count
from book_issues where return_date is null;

## book never issued

select * from books 
where book_id not in (select distinct book_id from book_issues);

## members who never taken book 

select * from members 
where members_id not in (select distinct member_id from book_issues);
