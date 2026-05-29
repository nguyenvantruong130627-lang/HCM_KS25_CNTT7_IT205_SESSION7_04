# =================================================================
# CHƯƠNG TRÌNH CHUẨN HÓA DỮ LIỆU ĐĂNG KÝ RIKKEI EDUCATION (KHÔNG DEF)
# =================================================================

# Nhập số lượng phiếu đăng ký
num_forms_str = input("Nhập số lượng phiếu đăng ký cần xử lý: ")

# Kiểm tra nếu người dùng nhập không phải là số
if not num_forms_str.isdigit():
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc.")
else:
    num_forms = int(num_forms_str)

    # Bẫy 1 — Số lượng phiếu đăng ký không hợp lệ (nhỏ hơn hoặc bằng 0)
    if num_forms <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
        print("Chương trình kết thúc.")
    else:
        # Vòng lặp xử lý từng phiếu đăng ký bằng số thứ tự cụ thể
        for i in range(1, num_forms + 1):
            print(f"\n--- Nhập dữ liệu cho phiếu thứ {i} ---")
            raw_data = input("Chuỗi đăng ký: ")

            # Tách chuỗi bằng dấu '|'
            parts = raw_data.split("|")

            # Bẫy 2 — Chuỗi nhập không đủ 4 phần dữ liệu
            if len(parts) != 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                continue  # Bỏ qua và chuyển sang phiếu tiếp theo

            # Chuẩn hóa dữ liệu bằng các method cơ bản và loại bỏ khoảng trắng
            student_name = parts[0].strip().title()
            course_name = parts[1].strip().title()
            student_id = parts[2].strip().upper()
            email = parts[3].strip().lower()

            # Bẫy 4 — Mã học viên quá ngắn (độ dài < 5)
            if len(student_id) < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                continue

            # Bẫy 3 — Email không chứa ký tự @
            if "@" not in email:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                continue

            # Xử lý logic tạo mã xác nhận (Ví dụ: RK-001_PYTHON-BASIC)
            # Chuyển tên khóa học thành viết hoa toàn bộ và thay khoảng trắng bằng dấu '-'
            course_code = course_name.upper().replace(" ", "-")
            confirmation_code = student_id + "_" + course_code

            # In ra thông tin kết quả sau khi đã chuẩn hóa thành công
            print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print(f"Học viên: {student_name}")
            print(f"Khóa học: {course_name}")
            print(f"Mã học viên: {student_id}")
            print(f"Email: {email}")
            print(f"Mã xác nhận: {confirmation_code}")