from book import book_details

def test_book_details():
    expected_output = (
        "Book Id:B103\n"
        "Book Title:Kalam\n"
        "Book author:Arun\n"
        "Year of public:2003\n"
    )
    assert product_details("B103", "Kalam", "Arun", 2003) == expected_output