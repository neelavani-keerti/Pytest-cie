def book_details(bid,btitle,bauthor,byear):
    result = (
        f"Book Id:{bid}\n"
        f"Book Title:{btitle}\n"
        f"Book author:{bauthor}\n"
        f"Year of public:{byear}\n"
    )
    return result

if __name__ == "__main__":
    bid ="B103"
    btitle ="Kalam"
    bauthor ="Arun"
    byear =2003

    print(book_details(bid,btitle,bauthor,byear))