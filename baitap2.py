books = []

def add_book():
    book_id = input("Nhập mã sách: ").strip().upper()
    title = input("Nhập tên sách: ").strip().title()
    author = input("Nhập tên tác giả: ").strip().title()

    try:
        quantity = int(input("Nhập số lượng sách: "))

        if quantity < 0:
            raise ValueError

        books.append({
            "id": book_id,
            "title": title,
            "author": author,
            "quantity": quantity
        })

        print("Thêm sách thành công!")

    except ValueError:
        print("Số lượng không hợp lệ!")


def display_books():
    if not books:
        print("Danh sách sách rỗng!")
        return

    print("===== DANH SÁCH SÁCH =====")

    for book in books:
        print(f"{book.get('id')} -{book.get('title')} - {book.get('author')} - {book.get('quantity')}")

def find_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


def search_book():
    book_id = input("Nhập mã sách: ").strip().upper()

    book = find_book(book_id)

    if book:
        print(book)
    else:
        print("Không tìm thấy sách!")


def borrow_book():
    book_id = input("Nhập mã sách: ").strip().upper()

    book = find_book(book_id)

    if book is None:
        print("Mã sách không tồn tại!")
        return

    try:
        if book["quantity"] <= 0:
            raise Exception("Sách đã hết!")

        book["quantity"] -= 1
        print("Mượn sách thành công!")

    except Exception as e:
        print(e)


def return_book():
    book_id = input("Nhập mã sách: ").strip().upper()

    book = find_book(book_id)

    if book:
        book["quantity"] += 1
        print("Trả sách thành công!")
    else:
        print("Không tìm thấy sách!")


def delete_book():
    book_id = input("Nhập mã sách cần xóa: ").strip().upper()

    book = find_book(book_id)

    if book:
        books.remove(book)
        print("Xóa sách thành công!")
    else:
        print("Không tìm thấy sách!")


def sort_books():
    books.sort(key=lambda x: x["quantity"])
    print("Sắp xếp thành công!")


def show_menu():
    print("""
===== LIBRARY MANAGEMENT =====
1. Thêm sách
2. Hiển thị danh sách sách
3. Tìm sách theo mã
4. Mượn sách
5. Trả sách
6. Xóa sách
7. Sắp xếp theo số lượng
0. Thoát
""")


def main():
    while True:
        show_menu()

        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                add_book()
            case "2":
                display_books()
            case "3":
                search_book()
            case "4":
                borrow_book()
            case "5":
                return_book()
            case "6":
                delete_book()
            case "7":
                sort_books()
            case "0":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()