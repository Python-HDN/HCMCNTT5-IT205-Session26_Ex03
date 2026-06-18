from abc import ABC, abstractmethod

class Companion(ABC):
    """Lớp trừu tượng khuôn mẫu chung cho mọi Bạn đồng hành."""
    def __init__(self, name: str, level: int = 1, **kwargs):
        # super() trong kiến trúc hợp nhất MRO sẽ chuyển các kwargs còn lại lên lớp tiếp theo
        super().__init__(**kwargs)
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        """Bắt buộc các lớp con phải triển khai kỹ năng đặc trưng."""
        pass

    def __add__(self, other):
        """
        Nạp chồng toán tử '+' xử lý tính năng Lai tạo (Operator Overloading).
        Giải quyết Bẫy 2: Ngăn chặn dị giáo lai tạo khác loài hoặc sai kiểu dữ liệu.
        """
        if type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        
        # Ghép tên, tăng cấp độ lên 1
        new_name = f"{self.name} {other.name}"
        new_level = max(self.level, other.level) + 1
        
        # Tự động xác định lớp hiện tại để trả về đối tượng chuẩn xác
        if isinstance(self, Dragon):
            return type(self)(
                name=new_name, 
                level=new_level, 
                bonus_atk=self.bonus_atk + other.bonus_atk, 
                bonus_speed=self.bonus_speed + other.bonus_speed
            )
        elif isinstance(self, Pet):
            return type(self)(
                name=new_name, 
                level=new_level, 
                bonus_atk=self.bonus_atk + other.bonus_atk
            )
        elif isinstance(self, Mount):
            return type(self)(
                name=new_name, 
                level=new_level, 
                bonus_speed=self.bonus_speed + other.bonus_speed
            )


class Pet(Companion):
    """Lớp Thú cưng hỗ trợ chiến đấu."""
    def __init__(self, name: str, bonus_atk: int = 0, level: int = 1, **kwargs):
        # Truyền các tham số còn lại lên chuỗi MRO
        super().__init__(name=name, level=level, **kwargs)
        self.bonus_atk = bonus_atk

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")


class Mount(Companion):
    """Lớp Thú cưỡi hỗ trợ di chuyển."""
    def __init__(self, name: str, bonus_speed: int = 0, level: int = 1, **kwargs):
        # Truyền các tham số còn lại lên chuỗi MRO
        super().__init__(name=name, level=level, **kwargs)
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


class Dragon(Pet, Mount):
    """
    Lớp Rồng Thần - Đa kế thừa từ cả Pet và Mount.
    Giải quyết Bẫy 3: Phân rã kwargs giúp lưu giữ trọn vẹn cả 2 chỉ số Atk và Speed.
    """
    def __init__(self, name: str, bonus_atk: int = 0, bonus_speed: int = 0, level: int = 1, **kwargs):
        # Chuyển tiếp tường minh các tham số cho từng nhánh lớp cha thông qua cooperative toán tử super()
        super().__init__(name=name, level=level, bonus_atk=bonus_atk, bonus_speed=bonus_speed, **kwargs)

    def unleash_skill(self):
        print(f">> {self.name} thị uy: ")
        # Kích hoạt cả hai kỹ năng chiến đấu và di chuyển
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


# =====================================================================
# THỰC THI & CHỐNG LỖI (MÔ PHỎNG KỊCH BẢN KỂM THỬ)
# =====================================================================
if __name__ == "__main__":
    print("=== KỊCH BẢN KIỂM TRA CHỐNG BẪY HỆ THỐNG ===")

    # -----------------------------------------------------------------
    # 1. Test Bẫy 1: Thử khởi tạo trực tiếp lớp trừu tượng Companion
    # -----------------------------------------------------------------
    print("\n[Test Bẫy 1] Khởi tạo trực tiếp Companion trừu tượng:")
    try:
        c = Companion("Lỗi Hệ Thống")
    except TypeError as e:
        print(f"-> Thành công ngăn chặn! Lỗi hệ thống: {e}")

    # -----------------------------------------------------------------
    # 2. Khởi tạo dữ liệu mẫu chuẩn cho Pet và tiến hành lai tạo
    # -----------------------------------------------------------------
    print("\n[Test Khởi Tạo & Lai Tạo Đúng Loài]")
    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)
    print(f"Pet 1: {p1.name} (Atk: +{p1.bonus_atk})")
    print(f"Pet 2: {p2.name} (Atk: +{p2.bonus_atk})")
    
    p3 = p1 + p2  # Tiến hành dung hợp qua toán tử '+'
    print(f">> Lai tạo thành công! Nhận được: {p3.name} (Cấp {p3.level}, Atk: +{p3.bonus_atk})")

    # -----------------------------------------------------------------
    # 3. Test Bẫy 2: Lai tạo sai loài (Pet + Mount) hoặc sai kiểu dữ liệu
    # -----------------------------------------------------------------
    print("\n[Test Bẫy 2] Thử thách lai tạo dị giáo:")
    m1 = Mount("Hắc Mã", bonus_speed=20)
    
    try:
        chaos_beast = p1 + m1
    except TypeError as e:
        print(f"-> Thành công chặn đứng (Pet + Mount): {e}")

    try:
        chaos_numeric = p1 + 100
    except TypeError as e:
        print(f"-> Thành công chặn đứng (Pet + Kiểu Số): {e}")

    # -----------------------------------------------------------------
    # 4. Test Bẫy 3: Đa kế thừa tích hợp chỉ số của Rồng Thần
    # -----------------------------------------------------------------
    print("\n[Test Bẫy 3] Kiểm tra nút thắt MRO của Rồng Thần:")
    d1 = Dragon("Rồng Lửa", bonus_atk=500, bonus_speed=200)
    print(f"Sinh vật: {d1.name}")
    print(f" - Chỉ số Tấn công (Atk): {getattr(d1, 'bonus_atk', 'Bị mất!')}")
    print(f" - Chỉ số Tốc độ (Speed): {getattr(d1, 'bonus_speed', 'Bị mất!')}")

    # -----------------------------------------------------------------
    # 5. Test Tính Đa Hình (Polymorphism) khi xuất chiến
    # -----------------------------------------------------------------
    print("\n[Test Tính Đa Hình] Đội hình kích hoạt trạng thái Chiến đấu:")
    active_companions = [p3, m1, d1]
    
    print("-" * 50)
    print("XEM ĐỘI HÌNH SINH VẬT ĐANG HOẠT ĐỘNG:")
    for idx, companion in enumerate(active_companions, 1):
        if isinstance(companion, Dragon):
            info = f"Atk: +{companion.bonus_atk} | Speed: +{companion.bonus_speed}"
            prefix = "[Dragon]"
        elif isinstance(companion, Pet):
            info = f"Atk: +{companion.bonus_atk}"
            prefix = "[Pet]"
        else:
            info = f"Speed: +{companion.bonus_speed}"
            prefix = "[Mount]"
        print(f"{idx}. {prefix} {companion.name} | Cấp: {companion.level} | {info}")
    print("-" * 50)

    print("\nTUNG CHIÊU ĐỒNG LOẠT (POLYMORPHISM):")
    for companion in active_companions:
        companion.unleash_skill()