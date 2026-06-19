from abc import ABC, abstractmethod


# Lớp cha: Khuôn mẫu Tướng (Nhưng không dùng thư viện ABC)
class Hero(ABC):

    @abstractmethod
    def use_ultimate(self):
        # Ném ra lỗi nếu lớp con quên ghi đè hàm này
        raise NotImplementedError(
            "Lớp con bắt buộc phải có chiêu cuối use_ultimate!")

# Lớp con 1: Pháp Sư (Code đúng)


class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Lỗi thiết kế)


class Assassin(Hero):
    # Lập trình viên quên ghi đè use_ultimate(), tự chế ra hàm mới
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


# --- KỊCH BẢN LỖI RUNTIME ---
print("--- LOADING TRẬN ĐẤU ---")
# Việc khởi tạo Sát Thủ diễn ra trót lọt, không hề có cảnh báo nào!
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình (Polymorphism)
for hero in team_heroes:
    hero.use_ultimate()


# 1. Vòng lòng for hero in team herro thể hiện tính đa hình
# vì team_heroes chứa nhiều hero kế thừa từ Hero là mage và assasin
# vì có chung 1 phương thức là use.ultimate
# nên lớp con sẽ tự chạy method của riêng nó

# 2. Nếu không dùng abc, đối tượng Assassin vẫn có thể được tạo ra dù quên viết use_ultimate().
# Game chỉ văng lỗi NotImplementedError tại lúc giao tranh,
# cụ thể là khi vòng lặp chạy đến hero.use_ultimate() của Assassin.
# Đây là lỗi muộn vì trận đấu đã load xong, người chơi đã vào game rồi mới bị crash,
# làm trải nghiệm rất tệ.


# 3. Nếu dùng ABC và @abstractmethod, mà Assassin không ghi đè use_ultimate(),
# lỗi sẽ văng ra ngay lúc tạo object Assassin().
# Tức là lỗi xảy ra ở giai đoạn loading ván đấu, không phải lúc giao tranh.
# Python sẽ không cho tạo object từ class còn thiếu abstract method.


# 4. Fail Fast nghĩa là phát hiện lỗi càng sớm càng tốt.
# Khi dùng Abstract Base Classes, class con bắt buộc phải hoàn thành các method quan trọng.
# Nếu thiếu use_ultimate(), chương trình báo lỗi ngay khi khởi tạo object,
# giúp lập trình viên sửa sớm thay vì để game crash giữa trận.