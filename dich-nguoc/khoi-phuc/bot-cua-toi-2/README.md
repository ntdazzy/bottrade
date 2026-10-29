# bot-cua-toi-2

Đã phục hồi kiểm giới hạn số lệnh chờ của tài khoản:
`Bot2OrderLimit.mqh`, **1.152/1.152 ca khớp** ở
`b2-order-limit-check-20261030-r7`. Chạy nguyên thân gốc
`0x3d640..0x3d690`; so ép số 64 bit xuống số 32 bit, số âm,
ngưỡng bằng/vượt, thứ tự gọi và mã lỗi đo sau khi trả về.
288 ca có giới hạn sau ép bằng 0 đều không hỏi tổng lệnh chờ.
Mã lỗi/phản hồi dịch vụ được cấp trong bộ kiểm; chưa phải lỗi
từ sàn thật hoặc chuỗi đặt lệnh đầy đủ. Bảy tệp `.mqh` biên dịch
**0 lỗi, 0 cảnh báo**; nguồn kiểm `b2-order-limit-20261030-r3`,
bộ ghép `b2-all-headers-api-20261030-r1`.
[Kết quả tại máy](bang-chung/kiem-gioi-han-lenh/b2-order-limit-check-20261030-r7/comparison.json).

Đã phục hồi phần gửi lệnh và tạo thông báo: **1.313/1.313 ca khớp**
trong `b2-trade-send-20261029-r21`, gồm 112 ca giữ mã lỗi có sẵn.
So nội dung yêu cầu/kết quả, chuỗi, đối số và thứ tự 12.806 lời gọi.
Sáu tệp `.mqh` ghép biên dịch **0 lỗi, 0 cảnh báo**. Phản hồi gửi
lệnh được cấp trong bộ kiểm; chưa gửi lên tài khoản hoặc ghép toàn EA.

| Phần | Bằng chứng gốc → nguồn | Cách kiểm và còn thiếu |
|---|---|---|
| Giới hạn lệnh chờ | `0x3d640..0x3d690` → `Bot2OrderLimit.mqh`; bên gọi `0x1d668`, `0x1e46d` | `kiem-gioi-han-lenh-bot-2.py`: giới hạn bằng 0 cho qua, còn lại so tổng lệnh `<` giới hạn; kiểm cả mã lỗi có sẵn/phản hồi được cấp. Chưa nối hai điểm gọi vào toàn luồng. |
| Gửi lệnh/thông báo | `0x950`, `0x23930`, `0x24310`, `0x263d0`, `0x266d0` → `Bot2TradeSend.mqh`, `Bot2TradeMessages.mqh` | `kiem-gui-lenh-bot-2.py`: nguyên thân gốc và giải phóng chuỗi; so với MQL5. Chưa tạo lỗi cấp phát hoặc lỗi dịch vụ làm đổi mã lỗi; chưa ghép chuỗi đặt/sửa/hủy/đóng của toàn bot. |

[Kết quả tại máy](bang-chung/kiem-gui-lenh/b2-trade-send-20261029-r21/comparison.json).
Nguồn kiểm: `b2-trade-send-check-20261029-r6`; bộ ghép:
`b2-all-headers-api-20261029-r7`. Lặp bằng tên lượt mới:
`prepare RUN`, `mql5 RUN --build BUILD`, `original RUN`, `compare RUN`.

Phần số học khối lượng đã khớp **768/768 ca**: 731 ca thường và
37 ca trả `false` tương ứng lỗi chia của mã gốc. Chưa phải toàn
hàm chạy thực tế: đổi tiền được cấp kết quả, tắt điều chỉnh sau
rút tiền và chưa so nội dung thông báo. Bốn tệp `.mqh` biên dịch
0 lỗi, 0 cảnh báo; chưa có EA đầy đủ.
[Bằng chứng](../danh-gia-doc-lap/volume-arithmetic-bot2-20261029-r1/README.md).

Đã phục hồi hàm kiểm khối lượng: **1.807 ca thường + 27 ca chia
cho 0 khớp**; so cả thông báo, thứ tự hỏi mức và mã lỗi. Ba tệp
`.mqh` hiện hành biên dịch 0 lỗi, 0 cảnh báo. Chưa có EA đầy đủ.
[Bằng chứng](../danh-gia-doc-lap/volume-validation-bot2-20261029-r1/README.md).

Đã chốt từ báo cáo đúng EX5: **62 cài đặt và 8 tiêu đề** theo thứ
tự, cùng giá trị của lượt chạy. Ba mục GMT được truyền đè đã đối
chiếu với cấu hình chạy. Kiểu khai báo, mặc định và vị trí lưu còn
chưa rõ; chưa viết khối nhập liệu theo suy đoán.
[Danh sách và bằng chứng](../danh-gia-doc-lap/inputs-bot2-20261029-r1/README.md).

Đã đọc trực tiếp ba vị trí lưu dùng cho bảng và mã nhận diện;
tên cài đặt tương ứng còn là ứng viên, chưa xác nhận bằng đổi
từng đầu vào. [Bằng chứng lệnh máy](../danh-gia-doc-lap/input-uses-bot2-20261029-r1/README.md).

Đã phục hồi hai chiều đổi tiền: **1.650/1.650 ca khớp từng byte**,
gồm toàn bộ thứ tự đọc tiền tệ/tỷ giá; thêm 4 ca chia 0 khớp loại
lỗi và lời gọi trước lỗi. Giữ nguyên nhánh CHF bị lặp của bản gốc.
Hai tệp `.mqh` hiện hành biên dịch 0 lỗi, 0 cảnh báo; chưa có EA đầy đủ.
[Bằng chứng](../danh-gia-doc-lap/currency-bot2-full-20261029-r1/README.md).

Đã phục hồi hàm đổi giờ mùa hè `Bot2AmericanDST`: **4.737/4.737 ca
khớp**, kể cả thứ tự lời gọi; biên dịch 0 lỗi, 0 cảnh báo. Dùng đúng
bản EX5 đã cài, SHA bắt đầu `390d8ab1`; bản EX5 cũ trong kho khác mã.
[Bằng chứng và giới hạn](../danh-gia-doc-lap/american-dst-bot2-20261029-r5/README.md).

Đang phân tích song song theo yêu cầu26/10/2026; bot1 vàbot3 vẫn ưu tiên.
Đã có bản chụp mới đúng EX5Goldbot One MT5 đã cài:86dải hàm,680chuỗi,
141nhãn dịch vụ đã đối chiếu cùng bản máy thử,81chữ ký. Đã xuất mã C
trung gian cho đủ86dải, giữ kết quả lỗi/hết thời gian ban đầu để tra.

**Chưa có EA MQL5 phục hồi hoặc phép so hai EA.** Xuất được C không có
nghĩa đã hiểu hoặc khôi phục thuật toán.

- [Danh sách mới có mã băm từng hàm](phan-tich/luot-20261026-data-r2/inventory-v3/inventory-v3.md).
- [Bằng chứng kiểm bản chụp](phan-tich/luot-20261026-data-r2/root-verification.json).
- [Hai bản EX5 và năm bộ cài đặt](phan-tich/khoi-dong-20261026-r1/README.md).

Cần chốt cài đặt, công thức/nhánh, thứ tự gọi và trạng thái từ bản mới,
rồi Codex viết và kiểm từng phần. Bản83hàm cũ giữ riêng, không
dùng số86để kết luận đã thấy toàn bộ EX5.

Đã đọc thêm raw đầu hàm đánh giá186c0..1f2b3, kiểm lạiSHA thân vàEX5,
chốt chỗ nhận chỉ số/giờ/lịch và cờ đầu; [bằng chứng mới](phan-tich/evaluation-entry-20261027-r1/README.md).
Chưa viết mã trước khi chốt các nhánh còn lại.
