"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]



def parse_seat(text):
    text = text.strip().upper()

    if len(text) < 2 or len(text) > 3:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    hang = text[:-1]
    chu = text[-1]

    if not hang.isdigit() or chu not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    hang = int(hang)

    if hang < 1 or hang > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return hang, chu


def group_rank(name):
    name = name.strip().lower()

    if name == "hỗ trợ đặc biệt":
        return 0
    elif name == "skyboss":
        return 1
    elif name == "thường":
        return 2
    else:
        raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    ticket = ticket.strip().upper()
    group = group.strip()
    seat = seat.strip().upper()

    # Kiểm tra mã vé
    if len(ticket) != 6 or ticket[:2] != "VJ" or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Kiểm tra mã vé đã tồn tại
    for passenger in passengers:
        if passenger[0].upper() == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    # Kiểm tra nhóm
    rank = group_rank(group)

    # Chuẩn hóa tên nhóm
    if rank == 0:
        group = "Hỗ trợ đặc biệt"
    elif rank == 1:
        group = "SkyBoss"
    else:
        group = "Thường"

    # Kiểm tra ghế
    parse_seat(seat)

    for passenger in passengers:
        if passenger[2].upper() == seat:
            raise ValueError(f"Ghế {seat} đã có người")

    passengers.append([ticket, group, seat])

    return ticket


def boarding_order(passengers):
    # Tạo bản sao để không thay đổi danh sách gốc
    result = []

    for passenger in passengers:
        result.append(passenger.copy())

    # Insertion sort
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        hang_key, chu_key = parse_seat(key[2])
        nhom_key = group_rank(key[1])

        while j >= 0:
            hang, chu = parse_seat(result[j][2])
            nhom = group_rank(result[j][1])

            # So sánh nhóm, hàng ghế và chữ ghế
            if nhom > nhom_key:
                doi = True
            elif nhom == nhom_key and hang < hang_key:
                doi = True
            elif nhom == nhom_key and hang == hang_key and chu > chu_key:
                doi = True
            else:
                doi = False

            if doi:
                result[j + 1] = result[j]
                j = j - 1
            else:
                break

        result[j + 1] = key

    return result


def board(passengers, k_text):
    try:
        k = int(k_text)
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")

    if k < 1 or k > len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")

    # Lấy danh sách theo thứ tự lên máy bay
    result = boarding_order(passengers)

    ma_ve = []

    for i in range(k):
        ma_ve.append(result[i][0])

    # Xóa khách đã lên máy bay khỏi danh sách chờ
    for ticket in ma_ve:
        for passenger in passengers:
            if passenger[0] == ticket:
                passengers.remove(passenger)
                break

    return ma_ve
