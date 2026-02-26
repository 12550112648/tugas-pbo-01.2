from datetime import date

class Book:
    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"Buku '{self.title}' berhasil dipinjam.")
        else:
            print(f"Buku '{self.title}' sedang tidak tersedia.")

    def return_book(self):
        self.is_borrowed = False
        print(f"Buku '{self.title}' telah dikembalikan.")


class Staff:
    def __init__(self, name: str, staff_id: str):
        self.name = name
        self.staff_id = staff_id


class Member:
    def __init__(self, name: str, member_id: str):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []  # List untuk menyimpan objek BorrowTransaction


class BorrowTransaction:
    def __init__(self, book: Book, member: Member, staff: Staff):
        self.book = book
        self.member = member
        self.staff = staff
        self.borrow_date = str(date.today())
        self.returned = False

    def borrow_book(self, book: Book, staff: Staff):
        if not book.is_borrowed:
            book.borrow()
            self.returned = False
            # Menambahkan transaksi ini ke riwayat member
            self.member.borrowed_books.append(self)
            print(f"{self.member.name} berhasil meminjam buku {self.book.title}")
        else:
            print("Gagal memproses peminjaman.")

    def return_book(self, book: Book, staff: Staff):
        book.return_book()
        self.returned = True
        print(f"Pengembalian selesai buku diterima oleh staff: {staff.name}")


# 1. OBJEK 
buku1 = Book("Laskar Pelangi", "Andrea Hirata", "978-602-123")
buku2 = Book("Laut Bercerita",  "Leila S. Chudori","978-602-424-694-5")
anggota1 = Member("ramadhan", "M001")
anggota2 = Member("Hafis","M002")
petugas1 = Staff("tom", "S001")

# EKSEKUSI
transaksi1=BorrowTransaction(buku1, anggota1, petugas1)
transaksi1.borrow_book(buku1, petugas1)
print(f"tanggal pinjam {transaksi1.borrow_date}")

transaksi2=BorrowTransaction(buku2, anggota2, petugas1)
transaksi2.borrow_book(buku2, petugas1)
print(f"tanggal pinjam {transaksi2.borrow_date}")

transaksi3=BorrowTransaction(buku1, anggota1, petugas1)
transaksi3.return_book(buku1, petugas1)





