from book_details import book
def test_book_details():
    expected_ouput=(
        "Book id = B103."
        "Book Title = Kalam."
        "Book author name = Arun."
        "Year of publication = 2003"
    )
    assert book_details('B103','Kalam','Arun',2003) == expected_ouput