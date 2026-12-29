# **Phân tích và thiết kế: thứ tự lên máy bay Vietjet**

## **1. Input / Output**

Chức năng 1: Xem thứ tự lên máy bay

Input: Không cần nhập.

Output: Hiển thị danh sách khách theo thứ tự ưu tiên. Nếu không còn khách thì in "Không còn khách chờ".

Chức năng 2: Check-in hành khách

Input: Mã vé, nhóm khách và ghế ngồi.

Output: Thêm khách vào danh sách và thông báo đã check-in.

Lỗi: Mã vé sai định dạng, mã vé đã tồn tại, nhóm không hợp lệ, ghế sai định dạng hoặc ghế đã có người.

Chức năng 3: Mời khách lên máy bay

Input: Số khách muốn mời.

Output: In mã vé của khách được mời và xóa những khách đó khỏi danh sách chờ.

Lỗi: Số khách phải từ 1 đến số khách đang chờ.

Chức năng 4: Thoát

Input: Chọn 4.

Output: Kết thúc chương trình.

## **2. Luồng chương trình**

Đầu tiên tạo danh sách khách bằng hàm make_passengers().

Sau đó hiển thị menu chính gồm 4 chức năng.

Nếu chọn 1 thì tạo bản sao danh sách, sắp xếp bằng Insertion sort rồi in thứ tự lên máy bay. Danh sách gốc không bị thay đổi.

Nếu chọn 2 thì nhập mã vé, nhóm và ghế. Kiểm tra dữ liệu, nếu hợp lệ thì thêm khách vào danh sách.

Nếu chọn 3 thì nhập số khách muốn mời. Nếu hợp lệ thì in mã vé và xóa khách khỏi danh sách chờ.

Nếu chọn 4 thì kết thúc chương trình.

Nếu nhập sai thì thông báo lỗi và quay lại menu chính.

## **3. Khóa so sánh ba tiêu chí**

Thứ tự sắp xếp gồm 3 tiêu chí:

- Nhóm khách: Hỗ trợ đặc biệt đứng trước, SkyBoss đứng thứ hai, Thường đứng cuối.
- Hàng ghế: Hàng lớn hơn đứng trước.
- Chữ ghế: Sắp xếp theo thứ tự A đến F.

Ví dụ: 31A đứng trước 31F vì cùng hàng 31 nhưng chữ A đứng trước chữ F.

12C đứng trước 10A vì hàng 12 lớn hơn hàng 10.

## **4. Insertion sort: giải thuật, lưu đồ, chạy tay**

a. Giải thuật

Đầu tiên lấy phần tử thứ hai làm key. So sánh key với các phần tử đứng trước. Nếu phần tử đứng trước có thứ tự thấp hơn thì dịch chuyển sang phải. Sau đó chèn key vào vị trí phù hợp. Tiếp tục thực hiện cho đến hết danh sách.

b. Lưu đồ

```plaintext
Bắt đầu
   |
Tạo bản sao danh sách
   |
i = 1
   |
Lấy key
   |
So sánh với phần tử trước
   |
Sai thứ tự?
 /       \
Có       Không
 |         |
Dịch phải  Chèn key
 |         |
So sánh tiếp
   |
Tăng i
   |
Hết danh sách?
 /       \
Chưa      Rồi
 |         |
Lặp lại   Kết thúc
```

c. Chạy tay trên 6 khách mẫu

Danh sách ban đầu:

VJ1001 - Thường - 12C

VJ1002 - SkyBoss - 2A

VJ1003 - Thường - 31F

VJ1004 - Hỗ trợ đặc biệt - 18B

VJ1005 - Thường - 31A

VJ1006 - SkyBoss - 1C

Sau lượt 1:

VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006

Sau lượt 2:

VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006

Sau lượt 3:

VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006

Sau lượt 4:

VJ1004, VJ1002, VJ1003, VJ1005, VJ1001, VJ1006

Sau lượt 5:

VJ1004, VJ1002, VJ1006, VJ1003, VJ1005, VJ1001

Kết quả cuối cùng:

VJ1004 - Hỗ trợ đặc biệt - 18B

VJ1002 - SkyBoss - 2A

VJ1006 - SkyBoss - 1C

VJ1005 - Thường - 31A

VJ1003 - Thường - 31F

VJ1001 - Thường - 12C

Insertion sort phù hợp với bài này vì danh sách khách thường gần như đã được sắp xếp. Thuật toán chỉ cần dịch chuyển những phần tử chưa đúng vị trí.
