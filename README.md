# BÀI THỰC HÀNH HỆ ĐIỀU HÀNH UBUNTU

## 1. Giới thiệu
Bài thực hành gồm 5 câu, sử dụng hệ điều hành Ubuntu để thao tác với thư mục, file CSV, Shell Script và Python.

## 2. Cấu trúc thư mục

```text
~/tensv_masv/
│
├── Linux/
│   ├── baiso1/
│   │   ├── baocao.csv
│   │   ├── baocao1.csv
│   │   ├── baocao2.csv
│   │   ├── tonghop.csv
│   │   ├── hang.csv
│   │   └── dem.sh
│   │
│   └── baiso2/
│
└── laptrinh/
    ├── shell/
    │   └── dem.sh
    │
    └── python/
        └── nguyento.py
```

## 3. Nội dung thực hiện

### Câu 1: Tạo cây thư mục
- Tạo thư mục gốc `tensv_masv` trong thư mục Home.
- Tạo thư mục `Linux` gồm `baiso1`, `baiso2`.
- Tạo thư mục `laptrinh` gồm `shell`, `python`.

### Câu 2: Xử lý file CSV
- Tạo file `baocao.csv` trong thư mục `baiso1`.
- File gồm ít nhất 5 dòng, mỗi dòng có 4 trường:
  - Tên hàng
  - Mã hàng
  - Tiền thuế
  - Thành tiền
- Sử dụng lệnh `cut` để lấy cột Tên hàng và Mã hàng, lưu vào `tonghop.csv`.
- Sử dụng lệnh `tail` để lấy 4 dòng cuối, lưu vào `hang.csv`.

### Câu 3: Nối file CSV
- Tạo file `baocao1.csv`.
- Sử dụng lệnh nối file để ghép nội dung `baocao.csv` và `baocao1.csv`.
- Lưu kết quả vào file `baocao2.csv`.

### Câu 4: Shell Script
Tạo file `dem.sh` trong thư mục `laptrinh/shell`.

Chức năng:
- Nhập một từ khóa từ bàn phím.
- Kiểm tra từ khóa xuất hiện bao nhiêu lần trong file `tonghop.csv`.
- Nếu không tìm thấy từ khóa, hiển thị thông báo:

```text
file tonghop.csv khong chua tu do
```

### Câu 5: Python
Tạo file `nguyento.py` trong thư mục `laptrinh/python`.

Chức năng:
- Nhập một số nguyên N từ bàn phím.
- Kiểm tra N có phải là số nguyên tố hay không.
- In kết quả ra màn hình.

## 4. Công nghệ sử dụng
- Hệ điều hành: Ubuntu Linux.
- Ngôn ngữ lập trình: Python 3.
- Shell Script: Bash.
- Xử lý dữ liệu: CSV, cut, tail, cat, grep.

## 5. Cách chạy chương trình

**Chạy Shell Script:**

```bash
cd ~/tensv_masv/laptrinh/shell
chmod +x dem.sh
./dem.sh
```

**Chạy Python:**

```bash
cd ~/tensv_masv/laptrinh/python
python3 nguyento.py
```

## 6. Kết luận
Thông qua bài thực hành, sinh viên được rèn luyện kỹ năng quản lý thư mục, thao tác với file CSV, sử dụng các lệnh Linux, viết Shell Script và lập trình Python cơ bản.