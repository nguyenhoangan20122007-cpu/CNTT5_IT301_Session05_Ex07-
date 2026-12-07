Phân tích lỗi bỏ món khỏi giỏ hàng GrabFood

Mục 1 – Chạy tay pop(0) trên giỏ ["A", "B", "C"] trước khi sửa

Ban đầu _data = ["A", "B", "C"] và _size = 3. Hàm lưu "A" để trả về.

j = 0. Dịch "B" từ vị trí 1 về vị trí 0. _data = ["B", "B", "C"], _size = 3.

j = 1. Dịch "C" từ vị trí 2 về vị trí 1. _data = ["B", "C", "C"], _size = 3.

Sau vòng dịch, hàm trả "A" nhưng quên giảm _size từ 3 xuống 2 và quên đặt _data[2] về None. Trạng thái đúng phải là _data = ["B", "C", None], _size = 2.

Bản sửa lưu chỉ số cuối trước khi xóa, dịch từng món sang trái, đặt ô cuối về None rồi giảm _size. Số lần dịch bằng chỉ số cuối trừ chỉ số món bị xóa. Khi lấy món cuối, hai chỉ số bằng nhau nên moves tăng 0 dù ô cuối vẫn được xóa.

Mục 2 – Vì sao pop() trả "Chè" mà giỏ vẫn còn "Chè"

Với giỏ năm món, index mặc định −1 được đổi thành 4. Hàm lưu đúng "Chè" ở vị trí 4. Vì món đó đứng cuối, vòng dịch không chạy. Mã cũ giữ nguyên _size = 5 và ô cuối vẫn chứa "Chè". Phương thức items() tiếp tục đọc cả năm ô nên vẫn hiển thị món này.

Mục 3 – Chạy tay remove("Trà đá") trước khi sửa

Trạng thái ban đầu sau hai lần pop là _data = ["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"], _size = 5.

j | _size | _data sau vòng | Diễn biến

0 | 5 | ["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"] | Khớp "Trà đá", gọi pop(0) và dịch bốn tham chiếu.

1 | 5 | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | Ly "Trà đá" thứ hai đã dồn từ vị trí 2 về 1. Hàm tiếp tục gọi pop(1) và dịch ba tham chiếu.

2 | 5 | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | Không khớp.

3 | 5 | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | Không khớp.

4 | 5 | ["Bánh mì", "Chè", "Chè", "Chè", "Chè"] | Không khớp.

Mã cũ thiếu return sau lần khớp đầu, nên vòng lặp chạy đủ năm lần so sánh và dịch tổng cộng bảy tham chiếu. Mã cũng thiếu lệnh báo ValueError sau vòng lặp, nên trường hợp không tìm thấy món kết thúc mà không có thông báo.

Mục 4 – Hai ly "Trà đá" đứng liền nhau

Giả sử đã sửa pop và giỏ có đúng hai ly "Trà đá" ở vị trí 0 và 1. Khi vòng lặp gặp ly đầu tại j = 0, pop xóa ly đó và dồn ly thứ hai về vị trí 0. Lượt kế tiếp tăng j lên 1, nên bỏ qua ly vừa dồn. Kết quả còn một ly, nhưng mã vẫn so sánh thừa với ô đã bỏ trống và có thể xóa thêm bản trùng ở vị trí xa hơn nếu có. Dùng return ngay sau pop bảo đảm mỗi lần gọi remove chỉ xóa lần xuất hiện đầu tiên.

Mục 5 – Số lần so sánh và số tham chiếu dịch

Với giỏ có n món, bảng ghi phần tăng của checks và moves trong một lần gọi remove sau khi sửa.

Vị trí món | checks | moves | Thời gian

Đầu giỏ | 1 | n − 1 | O(n)

Cuối giỏ | n | 0 | O(n)

Không có | n | 0 | O(n)

Nếu món đầu tiên khớp ở chỉ số i tính từ 0, hàm so sánh i + 1 lần và dịch n − i − 1 tham chiếu. Khi không có món, hàm so sánh hết n món rồi báo lỗi. Xóa ở cuối bằng pop có thời gian O(1). remove phải tìm món hoặc dịch phần còn lại, nên thời gian là O(n) và bộ nhớ phụ là O(1). Việc đặt ô cuối về None không được tính là dịch một tham chiếu.

Mục 6 – Bộ dữ liệu thử

Dữ liệu và thao tác | Kết quả mong đợi | Kết quả chạy sau khi sửa

Giỏ ["Chè"], gọi pop() | Trả "Chè", giỏ rỗng, _size = 0, _data = [None], moves = 0 | Khớp.

Giỏ rỗng, gọi pop() | Báo IndexError với thông báo Chỉ số ngoài phạm vi phần tử, giỏ vẫn rỗng và moves = 0 | Khớp.

Giỏ ["Trà đá", "Trà đá", "Chè"], gọi remove("Trà đá") | Còn ["Trà đá", "Chè"], checks = 1, moves = 2 | Khớp.

Giỏ ["Phở bò", "Chè"], gọi remove("Cơm tấm") | Báo ValueError với thông báo không tìm thấy món, giỏ giữ nguyên, checks = 2, moves = 0 | Khớp.

Trong kịch bản mẫu, pop() món cuối dịch 0 tham chiếu. pop(0) món đầu sau đó dịch 3 tham chiếu. remove("Trà đá") khớp ở lượt so sánh đầu và dịch thêm 2 tham chiếu. Lần remove("Cơm tấm") so sánh 2 món còn lại rồi báo lỗi. Kết thúc kịch bản, moves = 5 và checks = 3.
