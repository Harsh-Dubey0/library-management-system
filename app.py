from backend.book_service import *
from backend.issue_service import *
from backend.member_service import *
import streamlit as st



st.title("Library Management System")

menu = st.sidebar.selectbox("Main Menu", [
    "Dashboard",
    "Books",
    "Members",
    "Issue"
])

if menu == "Dashboard":

    st.subheader("Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Books", total_available_books())
    col2.metric("Issued Books", len(view_issued_books()))
    col3.metric("Overdue Books", len(overdue_books()))

    st.divider()

    st.subheader("Top Borrowed Books")

    data = top_borrowed_books()

    if data:
        st.dataframe(data)
    else:
        st.info("No data available")

elif menu == "Books":

    sub_menu = st.sidebar.radio("Books Menu", [
        "Add Book",
        "View Books",
        "Search Book",
        "Update Book",
        "Delete Book"
    ])

    if sub_menu == "Add Book":

        st.subheader("Add Book")

        title = st.text_input("Title")
        author = st.text_input("Author")
        category = st.text_input("Category")
        copies = st.number_input("Total Copies", min_value=1)

        if st.button("Add Book"):
            if title and author and category:
                msg = add_book(title, author, category, copies)
                st.success(msg)
            else:
                st.warning("Fill all fields")


    elif sub_menu == "View Books":

        st.subheader("Books List")

        books = view_books()
        st.dataframe(books)

        st.divider()

        st.metric("Total Available Books", total_available_books())


    elif sub_menu == "Search Book":

        st.subheader("Search Book")

        keyword = st.text_input("Enter keyword")

        if keyword:
            results = search_book(keyword)

            if results:
                st.dataframe(results)
            else:
                st.warning("No books found")


    elif sub_menu == "Update Book":

        st.subheader("Update Book")

        book_id = st.number_input("Book ID", min_value=1)
        title = st.text_input("New Title")
        author = st.text_input("New Author")
        category = st.text_input("New Category")
        copies = st.number_input("New Total Copies", min_value=1)

        if st.button("Update Book"):
            if title and author and category:
                update_book(book_id, title, author, category, copies)
                st.success("Book Updated")
            else:
                st.warning("Fill all fields")

    elif sub_menu == "Delete Book":

        st.subheader("Delete Book")

        book_id = st.number_input("Book ID", min_value=1)

        if st.button("Delete Book"):
            delete_book(book_id)
            st.success("Book Deleted")



elif menu == "Members":

    sub_menu = st.sidebar.radio("Members Menu", [
        "Add Member",
        "View Members",
        "Active Members"
    ])


    if sub_menu == "Add Member":

        st.subheader("Add Member")

        name = st.text_input("Name")
        email = st.text_input("Email")

        if st.button("Add Member"):
            if name and email:
                add_member(name, email)
                st.success("Member Added")
            else:
                st.warning("Fill all fields")


    elif sub_menu == "View Members":

        st.subheader("Members")

        st.dataframe(view_members())


    elif sub_menu == "Active Members":

        st.subheader("Active Members")

        st.dataframe(view_active_members())



elif menu == "Issue":

    sub_menu = st.sidebar.radio("Issue Menu", [
        "Issue Book",
        "Return Book",
        "Issued Books"
    ])


    if sub_menu == "Issue Book":

        st.subheader("Issue Book")

        books = view_books()
        book_ids = [b["book_id"] for b in books]

        members = view_members()
        member_ids = [m["members_id"] for m in members]

        book_id = st.selectbox("Select Book ID", book_ids)
        member_id = st.selectbox("Select Member ID", member_ids)
        due_date = st.date_input("Due Date")

        if st.button("Issue Book"):
            msg = issue_book(book_id, member_id, due_date)
            st.success(msg)


    elif sub_menu == "Return Book":

        st.subheader("Return Book")

        issue_id = st.number_input("Issue ID", min_value=1)

        if st.button("Return Book"):
            msg = return_book(issue_id)
            st.success(msg)


    elif sub_menu == "Issued Books":

        st.subheader("Issued Books")

        st.dataframe(view_issued_books())