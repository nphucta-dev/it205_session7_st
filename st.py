"""
Input:

raw_batch: str — chuỗi mã vạch thô, các sản phẩm phân cách bởi ;
Lựa chọn menu: str (cần validate → int)
Đuôi serial tra cứu: str (cần .strip())

Output:

Chức năng 1: In raw_batch nguyên bản
Chức năng 2: Bảng báo cáo f-string + tổng kết hợp lệ/tổng
Chức năng 3: Thông tin sản phẩm tìm thấy hoặc thông báo không tìm thấy
Chức năng 4: Lời chào kết thúc, thoát
"""

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

# VÒNG LẶP CHÍNH - Chạy liên tục cho đến khi người dùng chọn Thoát
while True:
 
    # In menu chính
    print()
    print("===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    print("================================================")
    lua_chon = input("Nhập lựa chọn của bạn (1-4): ").strip()
 
    # Bẫy 3: Validate lựa chọn menu — không phải số hoặc ngoài 1-4
    if not lua_chon.isdigit() or lua_chon not in ("1", "2", "3", "4"):
        print("⚠️  Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
        continue  # Quay lại đầu vòng lặp, hiển thị menu lại
 
    # CHỨC NĂNG 1: Hiển thị chuỗi mã vạch gốc
    if lua_chon == "1":
        print()
        print(">>> DỮ LIỆU GỐC TỪ MÁY QUÉT MÃ VẠCH:")
        print(raw_batch)
 
    # CHỨC NĂNG 2: Giải mã, làm sạch và in báo cáo kiểm kê
    elif lua_chon == "2":
 
        # Biến đếm — dùng int thuần, không dùng list
        so_hop_le = 0
        tong_san_pham = 0
 
        print()
        print("========== BÁO CÁO KIỂM KÊ LÔ HÀNG ==========")
 
        # In header bảng bằng f-string, căn cột bằng ký tự khoảng trắng
        print(f"{'MÃ SP':<8} | {'XUẤT XỨ':<8} | {'NĂM SX':<7} | {'SERIAL':<8} | TRẠNG THÁI")
        print("-" * 65)
 
        # Duyệt từng sản phẩm trong chuỗi raw_batch
        for item in raw_batch.split(";"):
 
            # Bước 1: Làm sạch khoảng trắng thừa và chuẩn hóa về CHỮ HOA
            ma_chuan = item.strip().upper()
 
            # Bỏ qua nếu sau khi strip() chuỗi rỗng
            if ma_chuan == "":
                continue
 
            tong_san_pham += 1
 
            # Bước 2: Tách mã thành 4 phần bằng dấu "-"
            parts = ma_chuan.split("-")
 
            # Kiểm tra cấu trúc hợp lệ — phải có đúng 4 phần
            if len(parts) != 4:
                print(f"{'???':<8} | {'???':<8} | {'???':<7} | {'???':<8} | ⚠️ Lỗi cấu trúc mã")
                continue
 
            # Bước 3: Gán từng phần vào biến riêng
            ma_loai    = parts[0]   # Ví dụ: LAP, MOU, KEY
            quoc_gia   = parts[1]   # Ví dụ: VN, US, JP
            nam_ngan   = parts[2]   # Ví dụ: 23, 24, 22
            serial     = parts[3]   # Ví dụ: 001, abc
 
            # Bước 4: Chuyển năm ngắn (2 chữ số) sang năm đầy đủ (4 chữ số)
            nam_day_du = "20" + nam_ngan   # "23" → "2023"
 
            # Bẫy 1: Kiểm tra serial — isdigit() trả True nếu chỉ toàn chữ số
            if serial.isdigit():
                trang_thai = "✅ Pass"
                so_hop_le += 1   # Chỉ đếm sản phẩm hợp lệ
            else:
                trang_thai = "❌ Lỗi Serial - Reject"
 
            # In một hàng của bảng bằng f-string
            print(f"{ma_loai:<8} | {quoc_gia:<8} | {nam_day_du:<7} | {serial:<8} | {trang_thai}")
 
        # In đường kẻ cuối bảng và dòng tổng kết
        print("-" * 65)
        print(f"✔ Đã giải mã thành công {so_hop_le} sản phẩm hợp lệ / Tổng số {tong_san_pham} sản phẩm.")
 
    # CHỨC NĂNG 3: Tra cứu nhanh theo đuôi Serial (2 ký tự cuối)
    elif lua_chon == "3":
 
        # Bẫy 2: Xóa khoảng trắng thừa trước và sau chuỗi người dùng nhập
        duoi_serial = input("Nhập 2 số cuối của Serial cần tìm: ").strip()
 
        da_tim_thay = False   # Cờ boolean — dùng để biết có tìm thấy không
 
        print()
        print(f">>> KẾT QUẢ TRA CỨU VỚI ĐUÔI SERIAL: '{duoi_serial}'")
        print("-" * 50)
 
        # Duyệt lại toàn bộ raw_batch lần thứ hai để tìm kiếm
        for item in raw_batch.split(";"):
 
            ma_chuan = item.strip().upper()
 
            if ma_chuan == "":
                continue
 
            parts = ma_chuan.split("-")
 
            # Bỏ qua nếu cấu trúc không hợp lệ
            if len(parts) != 4:
                continue
 
            ma_loai  = parts[0]
            quoc_gia = parts[1]
            nam_ngan = parts[2]
            serial   = parts[3]
 
            # So sánh 2 ký tự CUỐI của serial với chuỗi người dùng nhập
            # duoi_serial.upper() để không phân biệt hoa/thường khi tra cứu
            if serial[-2:] == duoi_serial.upper():
                nam_day_du = "20" + nam_ngan
                print(f"  Mã SP   : {ma_loai}")
                print(f"  Xuất xứ : {quoc_gia}")
                print(f"  Năm SX  : {nam_day_du}")
                print(f"  Serial  : {serial}")
                print("-" * 50)
                da_tim_thay = True
 
        # Nếu sau khi duyệt hết vẫn không khớp
        if not da_tim_thay:
            print(f"  Không tìm thấy sản phẩm nào có đuôi serial '{duoi_serial}'.")
 
    # CHỨC NĂNG 4: Thoát chương trình
    elif lua_chon == "4":
        print()
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break   # Thoát khỏi while True