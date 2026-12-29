"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")



def main():
    passengers = make_passengers()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-4): ")

        if chon == "1":
            if len(passengers) == 0:
                print("Không còn khách chờ")
            else:
                result = boarding_order(passengers)

                for i in range(len(result)):
                    print(f"{i + 1}. {result[i][0]} | {result[i][1]} | ghế {result[i][2]}")

        elif chon == "2":
            ticket = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")

            try:
                ma_ve = check_in(passengers, ticket, group, seat)
                print(f"Đã check-in {ma_ve}")

            except ValueError as e:
                print("Lỗi:", e)

        elif chon == "3":
            try:
                k = input("Số khách muốn mời: ")
                ma_ve = board(passengers, k)

                print("Mời lên máy bay:", ", ".join(ma_ve))

            except ValueError as e:
                print("Lỗi:", e)

        elif chon == "4":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")

if __name__ == "__main__":
    main()
