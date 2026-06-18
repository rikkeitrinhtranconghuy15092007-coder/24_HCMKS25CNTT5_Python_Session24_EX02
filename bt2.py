# Hệ thống Thẻ thành viên Rikkei Coffee - Tối ưu Toàn vẹn dữ liệu và Logic
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        
        # Khởi tạo giá trị ban đầu (vẫn đi qua setter để kiểm tra tính hợp lệ)
        self.__points = 0
        self.points = points  # Gọi setter để gán và kiểm tra dữ liệu đầu vào

    # --- ĐÓNG GÓI & KIỂM DUYỆT DỮ LIỆU ĐIỂM THƯỞNG ---
    
    # Getter: Cho phép đọc điểm an toàn
    @property
    def points(self):
        return self.__points

    # Setter: "Bộ lọc" ngăn chặn dữ liệu rác (Lỗ hổng 1)
    @points.setter
    def points(self, value):
        # Kiểm tra nếu KHÔNG PHẢI số nguyên HOẶC nhỏ hơn 0
        if not isinstance(value, int) or value < 0:
            print("[LỖI HỆ THỐNG]: Dữ liệu điểm không hợp lệ! Thao tác gán bị từ chối.")
        else:
            self.__points = value

    # Phương thức cộng điểm hợp lệ
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("[LỖI HỆ THỐNG]: Số điểm cộng thêm phải là số nguyên dương!")

    # --- PHƯƠNG THỨC TĨNH (UTILITY FUNCTION) ---
    
    # Giải quyết lỗ hổng 2: Biến hàm check voucher thành Static Method, loại bỏ 'self'
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN THAO TÁC ĐÃ ĐƯỢC KHẮC PHỤC CRASH ---

print("=== 1. KHỞI TẠO THẺ THÀNH VIÊN ===")
card1 = MemberCard("Le Van C", 100) 
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}\n")

print("=== 2. KIỂM THỬ TÍNH TOÀN VẸN DỮ LIỆU (ANTI-FRAUD) ===")
# Thu ngân vô tình gán điểm âm
print("Hành động: Thu ngân cố tình gán điểm = -50")
card1.points = -50 
print(f"-> Điểm sau khi gán lỗi: {card1.points} (Hệ thống giữ nguyên dữ liệu đúng)\n")

# Thu ngân vô tình gán điểm dạng chuỗi
print("Hành động: Thu ngân cố tình gán điểm = 'một trăm'")
card1.points = "một trăm"
print(f"-> Điểm sau khi gán lỗi: {card1.points} (Hệ thống không bị sập/crash)\n")

print("=== 3. KIỂM THỬ LOGIC KHUYẾN MÃI (STATIC METHOD) ===")
# Thu ngân muốn check nhanh hóa đơn 250k của khách vãng lai trực tiếp từ Class MemberCard
bill_1 = 250000
result_1 = MemberCard.is_eligible_for_voucher(bill_1)
print(f"Hóa đơn {bill_1:,} VNĐ gọi trực tiếp từ Class có được tặng Voucher không? -> {result_1}")

bill_2 = 150000
result_2 = MemberCard.is_eligible_for_voucher(bill_2)
print(f"Hóa đơn {bill_2:,} VNĐ gọi trực tiếp từ Class có được tặng Voucher không? -> {result_2}")