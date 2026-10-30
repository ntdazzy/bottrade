# Bản đồ phân tích và danh sách chống bỏ sót — bot 1 và 3

Trạng thái: **đang phân tích, chưa xác nhận đã hiểu toàn bộ EX5**.
Quy tắc hiện hành nằm ở [AGENTS.md](../../AGENTS.md). Mọi phần chưa rõ
phải được phân tích tiếp trước khi viết luật tương ứng.

Cập nhật luồng bot 1: đã nối vốn/số dư, rút tiền, mức vốn cao
nhất, vốn đặt tay và hai cờ nến từ `0x11176` tới trả về
`0x16da0`; khớp **28/28 ca** ở `b1-account-tick-flow-20261030-r1`.
Giữ trạng thái qua giờ, chặn lỗ ngày, H1 và giao dịch; không
thêm phần tính khối lượng vào đầu lượt. Còn cổng đầu/quyền dùng,
khởi động và toàn EA. [Nguồn và bằng chứng](bot-cua-toi-1/README.md).

Cập nhật luồng bot 1: chọn giờ đã nối tới chặn lỗ ngày, H1, hai
đường giao dịch, bảng và trả về `0x1128e..0x16da0`; khớp
**15/15 ca**, 50 lượt đánh giá trong `b1-timed-tick-flow-20261030-r2`.
Hai kênh ghi giờ/giao dịch dùng cùng máy và vùng nhớ; không đặt
lại trạng thái tại điểm nối. Còn vốn/quyền dùng trước đó, khởi
động và toàn EA. [Nguồn và bằng chứng](bot-cua-toi-1/README.md).

Cập nhật điều khiển giờ bot 1: `0x1128e..0x11bd6` đã nối nguyên
hàm mùa hè Mỹ và lấy độ lệch giờ trong cùng bộ nhớ; khớp
**1.150/1.150 ca** ở `b1-broker-time-controller-20261030-r1`.
So cache Mỹ/Châu Âu, thử lại/lỗi, giờ tự động/thủ công và cả
9 trường trước từng lời gọi. Còn nối vốn/quyền dùng phía trước,
chặn lỗ ngày phía sau và toàn EA. [Bằng chứng](bot-cua-toi-1/README.md).

Cập nhật phần giờ của bot 1/3: phục hồi hàm đọc phản hồi trang
giờ chuẩn và tính độ lệch nguyên giờ, `0x17d20` / `0x20150`.
Hai bản khớp **685/685 ca mỗi bot**, gồm lỗi đổi giờ ngay lần
đầu/cả hai lần; đã giữ giờ khởi đầu bằng 0 như vùng nhớ gốc.
Chưa ghép điều khiển tự chọn giờ vào luồng chính hoặc chạy mạng
hộp thoại thật. [Bot 1](bot-cua-toi-1/README.md), [bot 3](bot-cua-toi-3/README.md).

Cập nhật luồng bot 3: nối chặn lỗ ngày từ `0x19084` qua H1/hai
đường xử lý tới trả về `0x1fb77`, khớp **13/13 ca** ở
`b3-daily-tick-flow-20261030-r4`. Có 6 ca thoát sớm đúng chỗ;
phần đóng/xóa chèn thẳng trong điều phối chạy nguyên mã gốc.
Còn phần đầu vốn/giờ/quyền dùng, khởi động và toàn EA.
[Nguồn, bằng chứng, giới hạn](bot-cua-toi-3/README.md).

Cập nhật luồng bot 1: nối chặn lỗ ngày từ `0x11bd6` qua H1/hai
đường xử lý đến trả về `0x16da0`, khớp **13/13 ca** ở
`b1-daily-tick-flow-20261030-r2`. Có 6 ca thoát sớm đúng chỗ và
chạy nguyên thân đóng vị thế/xóa lệnh chờ. Còn phần đầu vốn/
giờ/quyền dùng, khởi động và toàn EA.
[Nguồn, bằng chứng, giới hạn](bot-cua-toi-1/README.md).

Cập nhật P07/luồng bot 1: nối kiểm nến H1 trước hai đường xử lý
từ `0x11ed7` tới trả về `0x16da0`, khớp **9/9 ca** ở
`b1-hourly-tick-flow-20261030-r1`. Giữ riêng giá trị so lần đầu
và giá trị lưu lần hai, cả khi tên mã đổi giữa hai lần đọc.
Còn phần trước, ghép khởi động và toàn EA.
[Nguồn, bằng chứng, giới hạn](bot-cua-toi-1/README.md).

Cập nhật luồng bot 1: nối cả đường vòng chiến lược và đường
đánh giá trực tiếp từ `0x11f3f` tới trả về `0x16da0`, khớp
**9/9 ca** ở `b1-tick-trade-flow-20261030-r3`. Có 6 lượt trực tiếp,
mã rỗng/NULL, vị thế mua/bán trùng mã; cùng trạng thái qua bảng
và số dư cuối lượt. Còn phần trước, nối khởi động và toàn EA.
[Nguồn, bằng chứng, giới hạn](bot-cua-toi-1/README.md).

Cập nhật P07/luồng bot 3: nối kiểm nến H1 từ `0x194ef` qua cả
hai đường xử lý đến trả về, khớp **7/7 ca** trong
`b3-hourly-tick-flow-20261030-r3`. Đã so lần đọc đầu/thứ hai và
việc đổi mã trong lời gọi; giữ kết quả kiểm giờ xuyên vòng chiến
lược. Còn phần trước, ghép khởi động và toàn EA.
[Nguồn, bằng chứng, giới hạn](bot-cua-toi-3/README.md).

Cập nhật luồng bot 3 trước đó: `Bot3TickTradeFlow.mqh` nối cả đường vòng
chiến lược và đường đánh giá trực tiếp từ `0x19550` tới trả về,
khớp **10/10 ca** trong `b3-tick-trade-flow-20261030-r4`, gồm
7 lượt trực tiếp. Trạng thái ban đầu vẫn được cấp; còn phần trước,
nối khởi động, đủ nhánh lỗi, ảnh bảng và phép so hai EA hoàn chỉnh.
[Nguồn/cách kiểm/giới hạn](bot-cua-toi-3/README.md).

Cập nhật luồng bot 3 trước đó: nối chọn mã/dọn bảng ảo vào vòng thật và
phần cuối, khớp **22/22 ca** ở `b3-configured-real-trading-20261030-r2`.
Đã giữ cả chuỗi bổ sung nội bộ `0x6d200` và mã lỗi khi chuỗi rỗng/
NULL; nguồn cài đặt của chuỗi này còn chưa xác định. Phạm vi gốc
`0x19550..0x1fb77`; còn nhánh đánh giá trực tiếp, phần trước đó,
ghép khởi động và toàn EA. [Nguồn/cách kiểm](bot-cua-toi-3/README.md).

Cập nhật P04/P11/P24/P29 trước đó của bot 3: nối vòng thật qua phần cuối bảng/
số dư đến trả về `0x1fb77`, khớp **9/9 ca** trong
`b3-real-trading-tail-20261030-r2`. Nguồn `Bot3DispatchTail.mqh`
khớp thứ tự hai thân bảng, 9 hàng, nến M5 và bộ đếm số dư.
Còn phần đầu điều phối, ghép khởi động và toàn EA.
[Nguồn, cách kiểm và giới hạn](bot-cua-toi-3/README.md).

Cập nhật P04/P11/P24 trước đó của bot 3: vòng `0x1a68e..0x1f501` đã chạy
thân chuẩn bị/đánh giá/lịch sử/sắp xếp thật, khớp **14/14 ca** ở
`b3-real-trading-loop-20261030-r2`. 53 lượt đánh giá, 44 lượt lịch
sử; giữ cùng trạng thái giữa các chiến lược, kể cả chỉ còn lệnh mở.
Còn phần đầu/cuối điều phối, khởi động và phép so hai EA đầy đủ.
[Nguồn, phạm vi và bằng chứng](bot-cua-toi-3/README.md).

Cập nhật P04/P06/P11/P25 trước đó của bot 3: đã nối nạp chiến lược, chuẩn bị
và đánh giá thật trong cùng bộ nhớ, khớp 28/28 ca ở
`b3-setup-evaluation-20261030-r5`. Sửa ba giá trị truyền thiếu
và nhánh dừng lỗ theo `UseHL_TrailingSL` ở chiến lược chỉ số 2/3.
Mỗi ca một chiến lược; còn vòng nhiều chiến lược và toàn EA.
[Vị trí gốc, nguồn, cách kiểm](bot-cua-toi-3/README.md).

Cập nhật P11/P29 trước đó của bot 3: phần đánh giá đã chạy tới trả về thật
`0x2291f`, khớp 57/57 ca trong `b3-observed-return-20261030-r1`.
Giữ trạng thái gốc `0x744b0=1`, không chạy phần quyền dùng; mỗi ca
đủ 8 lần dọn chuỗi, 15 thanh ghi và khung gọi được khôi phục.
Chưa nối chuẩn bị/vòng chiến lược hoặc toàn EA.
[Nguồn và giới hạn](bot-cua-toi-3/README.md).

Cập nhật P04/P11/P24/P29 hiện hành: bot 1 đã nối chọn mã và dọn
bảng vào toàn đoạn kinh doanh đang kiểm `0x11f3f..0x16da0`, khớp
**13/13 ca** trong `b1-configured-real-trading-20261029-r6`. Giữ cùng
bộ nhớ qua 23 lượt đánh giá, lịch sử và thân bảng thật. Chưa gồm
phần trước `0x11f3f`, đường đánh giá trực tiếp, khởi động hoặc EA.
[Phạm vi và bằng chứng](bot-cua-toi-1/README.md).

Cập nhật P04/P11/P24/P29 trước đó: bot 1 đã chạy nguyên hai thân bảng
ở cuối vòng và trả về, khớp **10/10 ca** trong
`b1-real-trading-panels-20261029-r2`. Có 23 lượt đánh giá/lịch sử,
10 lượt bảng mở và 8 lượt bảng lịch sử cuối vòng; chưa gồm chọn
mã/dọn bảng phía trước, ảnh bảng và toàn EA. [Phạm vi](bot-cua-toi-1/README.md).

Cập nhật P04/P11/P24/P29 trước đó: bot 1 đã nối vòng thật qua phần cuối
cập nhật bảng/số dư đến trả về `0x16da0`, khớp 8/8 ca trong
`b1-real-trading-tail-20261029-r5`. Có 21 lượt đánh giá/lịch sử,
42 yêu cầu gửi giả; giữ chung bộ nhớ và kiểm khôi phục khung gọi.
Hai thân bảng cuối được ghi đối số/thay đổi kiểm tra; chưa chạy
phần đầu chọn mã/dọn bảng hoặc toàn EA. [Phạm vi](bot-cua-toi-1/README.md).

Cập nhật P04/P11/P24 trước đó: bot 1 đã so vòng `0x12424..0x16730` qua
`Bot1StrategyDispatcher.mqh`, dùng thân chuẩn bị/đánh giá/lịch sử
thật và giữ cùng trạng thái. Lượt `b1-real-trading-loop-20261029-r10`
khớp 10/10 ca: 51 lần đánh giá, 43 lần lịch sử, 102 yêu cầu gửi giả.
Chưa gồm chọn mã/dọn bảng phía trước, cập nhật bảng/số dư phía sau,
mọi nhánh lỗi và toàn EA. [Nguồn, bằng chứng và giới hạn](bot-cua-toi-1/README.md).

Giới hạn mới phát hiện ngày 28/10: phép cộng hai giá trị NaN trong
Unicorn có thể khác CPU thật (đã đo 15/100 cặp). Bộ kiểm lịch sử mới
đã dùng CPU thật cho ba phép cộng; phải rà các ca NaN trong bộ kiểm
cũ trước kết luận 100%. [Bằng chứng](danh-gia-doc-lap/strategy-history-20261028-r1/nan-add-cpu-probe.json).

## Đầu vào và độ bao phủ hiện biết

| Nội dung | Bot 1 | Bot 3 |
|---|---|---|
| Tên gốc | Gold Trade Pro MT5 | The Gold Reaper MT5 |
| SHA-256 EX5 chuẩn | `a3b0de423a06e10ebedc279307b93d7cb9188ba2bb5de77131a913c865b0e922` | `ee063d3d87490afe24e2f4ce85f6b05659320e297b102efd70207f71ca2feb83` |
| Hàm trong bảng mã chụp | 84 | 82 |
| Hàm đã được liệt kê từng dòng | 84/84 | 82/82 |
| Dòng đầu vào đã quan sát | 72: 64 cài đặt, 8 tiêu đề | 80: 71 cài đặt, 9 tiêu đề |
| Đã nối vị trí lưu và kiểm mặc định | 72/72 dòng; 648/648 lần so | 80/80 dòng; 720/720 lần so |
| Nơi gọi nội bộ chưa có trong bảng được quét | 0 | 0 |
| Địa chỉ gọi ngoài trực tiếp chưa có nhãn trong lần quét | 0, đã đối chứng thêm 10 | 0, đã đối chứng thêm 9 |

Hàm phụ sắp xếp lịch sử đã có nguồn riêng cho cả hai bot: bot 1
`0x47950`, bot 3 `0x557f0`. Lượt `history-sort-20261025-r1` chạy
512 ca thường mỗi bot, khớp 512/512 từng byte giữa mã gốc và MQL5,
biên dịch 0 lỗi/0 cảnh báo. Đây chỉ là hàm phụ; chưa chứng minh toàn
bộ phần lịch sử hoặc EA.

Danh sách đầy đủ từng hàm và từng dòng cài đặt:

- [Bot 1](ban-do-bot-1-3/luot-20261025-r5/bot-1.md), [dữ liệu chi tiết](ban-do-bot-1-3/luot-20261025-r5/bot-1.json).
- [Bot 3](ban-do-bot-1-3/luot-20261025-r5/bot-3.md), [dữ liệu chi tiết](ban-do-bot-1-3/luot-20261025-r5/bot-3.json).
- [Biên nhận lập danh sách](ban-do-bot-1-3/luot-20261025-r5/summary.json).

Mỗi hàm có vị trí gốc, dòng C, các hàm gọi/được gọi, lời gọi MT5, mã
điều phối, chuỗi liên quan, biến dùng chung, nguồn dựng lại và bằng
chứng kiểm thành phần nếu có. Các mô tả chỉ nói phần đã thấy trong mã.
Chưa xem số hàm này là toàn bộ mã có thể chạy của EX5; lời gọi qua bảng
hoặc nhánh chưa chạy còn phải kiểm riêng.

Đã so các đoạn ghi tổng và trung bình sau từng chiến lược: bot 1
**1.920/1.920 ca**, bot 3 **2.160/2.160 ca**; kết quả lịch sử được cấp.
Nguồn mới đã nối chuẩn bị → đánh giá → thống kê và kiểm hai lượt có thay
thân đánh giá/lịch sử bằng bộ ghi. Chưa kiểm điều phối hay EA đầy đủ;
[phạm vi](danh-gia-doc-lap/strategy-cycle-20261028-r1/README.md).

Đã đối chiếu thêm [toàn bộ dòng cài đặt đã thấy](PHAN-TICH-CAI-DAT-BOT-1-3.md)
trong 18 lượt chạy riêng. Tên/thứ tự trong nhật ký, vị trí lưu và mặc
định đã chốt. Lượt mới đã đọc trực tiếp 152 nhãn nhìn thấy và nối đủ
28 lựa chọn của bảy menu; còn kiểu khai báo/phạm vi và tác dụng đầy đủ. Hai
đoạn [chọn chiến lược bot 3](PHAN-TICH-CHON-CHIEN-LUOC-BOT-3.md) đã
khớp 7.724 ca phân tích với mã gốc; nguồn MQL5 mới cũng khớp đủ 7.724
ca. [Tám nhánh bật/tắt bot 1](PHAN-TICH-BAT-TAT-BOT-1.md) đã khớp đủ
256 tổ hợp, qua 2.048 lần kiểm nhánh; nguồn MQL5 mới khớp 256 ca.
[Báo cáo nguồn mới](PHAN-TICH-CHON-CHIEN-LUOC-MQL5-BOT-1-3.md).
Đã viết MQL5 nạp vốn/tên lưu/mốc thời gian, khớp 616 ca mỗi bot;
[phạm vi menu và khởi động mới](PHAN-TICH-MENU-VA-KHOI-TAO-BOT-1-3.md).

## Danh sách các phần phải phân tích và phục hồi

Khởi tạo đã bổ sung phần ba lịch tin/chọn mốc chung: **637/637 ca mỗi
bot**. Dữ liệu dự phòng và hai cờ: **108/108 ca mỗi bot**, so đủ 900 ô
và giữ đuôi chưa ghi. Đã sửa tài liệu cũ bị thiếu NFP bot 1 và nhầm
bộ chọn tin thành khởi tạo tài khoản. Chưa là toàn OnInit/EA;
[thứ tự và phần còn thiếu](danh-gia-doc-lap/initialization-flow-20261028-r1.md).

Bot 1 thêm ngữ cảnh trước chuẩn bị đầu: 298/298 ca, gồm bình luận,
mã nhận diện gốc, các bộ đếm, kích thước ô, đuôi mã và mã lỗi. Giá
trị nối từ phần vốn được cấp; chưa phải toàn OnInit.
[Phạm vi](danh-gia-doc-lap/startup-context-20261028-r1/README.md).

Bot 1 đã phục hồi 41 đầu vào chuẩn bị nội bộ từ lần chạy gốc thật với
tám chiến lược tắt; đọc đủ 54 trường. Nguồn kiểm bốn bộ dữ liệu khớp
và giữ 13 trường người dùng. Chưa phải mọi đầu ra khởi tạo tĩnh hoặc
toàn EA. [Phạm vi](danh-gia-doc-lap/startup-inputs-20261028-r1/README.md).

Bot 1 thêm đoạn sau chuẩn bị đầu `0x3cab..0x4e77`: **315/315 ca**,
54 trường và 1.800 ô bảng; giữ mốc tuần, số dư và cột thứ ba khi cờ
xóa cả bảng tắt. Hai bản sai cũ bị từ chối. Còn tên đối tượng/lịch sử/
hiển thị cuối khởi tạo và các lỗi; chưa là toàn OnInit hoặc EA.
[Phạm vi](danh-gia-doc-lap/startup-trading-state-20261028-r1/README.md).

Bot 1 đã dựng phần cuối `0x4e77..0x5658`: **309/309 ca**, tạo bốn
chuỗi lệnh, lưu giờ, quét lịch sử và gọi ba bước hiển thị đúng thứ tự.
[Phạm vi phần cuối](danh-gia-doc-lap/startup-tail-20261028-r1/README.md).
Đã nối liên tục từ `0x3cab` tới trả về: **639/639 ca**, 124 giá trị,
1.800 ô bảng, 23.747 lời gọi; giữ chung khối lượng/chỉ số/giờ/vé lệnh.
Hai hàm tìm mức và ba hàm bảng được cấp kết quả trong phép kiểm nối.
Còn phần trước khởi tạo, lỗi, các sự kiện và EA hoàn chỉnh.
[Phạm vi đoạn nối](danh-gia-doc-lap/startup-joined-20261028-r1/README.md).
Đã sửa bản nối trên sau khi đối chiếu thân chuẩn bị: bình luận giao
dịch `0x62470` khác bình luận chuẩn bị `0x62480`. Lượt mới **655/655 ca**,
125 giá trị; bản cố ý đọc nhầm bị phát hiện 651 ca. Kết quả này thay
phạm vi nối r1, chưa là toàn OnInit/EA.
[Bằng chứng sửa](danh-gia-doc-lap/startup-comment-binding-20261028-r1/README.md).
Đã đưa thân chuẩn bị `0x7500` vào luồng từ `0x3c9d` tới trả về:
**161/161 ca**, 224 giá trị và 1.800 ô bảng; ba ca lỗi mảng/chia 0
dừng đúng và không sang phần cuối. Còn phần trước khởi tạo và toàn EA.
[Bằng chứng nối chuẩn bị](danh-gia-doc-lap/startup-preparation-flow-20261028-r1/README.md).
Đã nối thêm ngữ cảnh, từ `0x3827` tới trả về `0x5658`: **459/459 ca**,
238 giá trị, 1.800 ô bảng và 25.100 lời gọi. Giữ chung mã giá/mã
chiến lược/bình luận qua cả ba phần; điều kiện từ phần tài khoản
được cấp. Còn phần trước ngữ cảnh và toàn EA.
[Bằng chứng nối ngữ cảnh](danh-gia-doc-lap/startup-context-flow-20261028-r1/README.md).
Đã nối từ phần vốn `0x126c` qua lịch dự phòng đến trả về `0x5658`:
**93/93 ca**, 247 giá trị và 2.700 ô bảng/lịch. Sửa thứ tự ghi vốn
cao nhất theo lỗi so trạng thái trước thông báo; kiểm lại **616/616
ca vốn** vẫn khớp. Còn đoạn trước vốn, các sự kiện và toàn EA.
[Bằng chứng nối vốn](danh-gia-doc-lap/startup-account-flow-20261028-r1/README.md).
Đã nối phần tin vào trước vốn, chạy `0xd60..0x5658`: **239/239 ca**,
248 giá trị và 2.700 ô bảng/lịch. Sửa lỗi giữ cài đặt vốn trước lời
gọi tin. Ba hàm lấy lịch được cấp kết quả; chưa gồm cổng quyền dùng
hoặc toàn EA. [Bằng chứng](danh-gia-doc-lap/startup-news-flow-20261028-r1/README.md).
Đã đưa nguyên ba thân lấy lịch vào luồng `0xd60..0x5658`:
**158/158 ca**, 248 giá trị, 2.700 ô bảng/lịch và 12.853 lời gọi.
Phản hồi dịch vụ lịch được cấp; thuật toán tìm/chọn lịch gốc chạy
thật. Đã sửa bộ ghi để lỗi mới không bị lỗi cũ che mất. Còn cổng
quyền dùng và các thân con còn lại/toàn EA.
[Bằng chứng lịch thật](danh-gia-doc-lap/startup-real-calendars-20261028-r1/README.md).
Đã chạy tiếp nguyên hai thân tìm mức và hai thân kiểm lệnh gần:
**85/85 ca**, 248 giá trị và 2.700 ô bảng/lịch; không còn cấp sẵn
kết quả mức giá trong phép nối. Còn ba hàm bảng, cổng quyền dùng
và toàn EA. [Bằng chứng](danh-gia-doc-lap/startup-real-entry-20261028-r1/README.md).
Đã đưa ba thân hàm bảng vào cùng luồng sau cổng: **42/42 ca**,
248 giá trị, 2.700 ô bảng/lịch và 57.592 lời gọi. 41 ca bật bảng
đều tạo 45 đối tượng; chưa so ảnh vẽ thật. Bộ chạy chặn nếu chạm
mã kiểm quyền. [Bằng chứng](danh-gia-doc-lap/startup-real-panels-20261029-r1/README.md).

Vị trí trong bảng là số tính từ đầu vùng mã của mỗi bot. Chi tiết dòng
và lời gọi tra ở hai danh sách trên. “Đã so phần” có nghĩa đã có một
phép đối chiếu trong phạm vi cụ thể; không đánh dấu hoàn tất cả hàng.

| Mã | Phần bắt buộc | Bằng chứng gốc, bot 1 / bot 3 | Tình trạng và phần phải chốt |
|---|---|---|---|
| P01 | Đúng EX5, dữ liệu và cấu hình | Mã SHA-256, bản chụp, nhật ký gốc | Đã có; cần giữ đúng bản chuẩn ở mọi lượt kiểm |
| P02 | Tất cả đầu vào và nhóm cài đặt | 72/80 dòng, 18 bản chụp và ảnh cửa sổ mới | Đã nối vị trí/mặc định, đọc nhãn nhìn thấy và 28 lựa chọn/7 menu; đã sửa đủ72/80dòng và7menu, nạp4/10bộ .set khớp288/800giá trị; chưa kiểm ảnh menu mới; còn kiểu/phạm vi ẩn và tác dụng toàn bộ |
| P03 | Khởi tạo, sự kiện và dừng | `0xc30`, `0x20a00`, `0x1f5e0`, `0x22750` / `0xc30`, `0x2bb80`, `0x2a800`, `0x2dd30` | Đã dựng/so phần nạp vốn 616 ca mỗi bot; phần dọn khi thoát đã sửa điều kiện cờ bằngđúng1 và khớp62/62ca mỗi bot (vòng xóa 100×5, bảng 100×10, vòng 10, nhánh 300, giải phóng chỉ báo và xóa toàn biểu đồ); còn viết/kiểm hàm khởi tạo, sự kiện MT5, lỗi và nối EA |
| P04 | Chọn/bật/tắt chiến lược | `0x10f60` / `0xc30`, `0x17f00`; bảng 8/9 chiến lược | Đã dựng nguồn chọn cờ/chế độ; bot 1 khớp 256 ca, bot 3 khớp 7.724 ca. Bot 1 đã nối vòng gọi tám chiến lược; so liên tục cổng/thứ tự 896/896 ca với thân chiến lược thay bằng bộ ghi. Bot 3 đã nối quét lệnh vào vòng chín chiến lược và đọc cờ sau chuẩn bị; cổng/thứ tự/cờ khớp 5.563/5.563 ca với thân đánh giá thay bằng bộ ghi; quét riêng 543/543 ca. Còn EA và đối chiếu toàn bộ hành vi khi tắt. [Bot 1](danh-gia-doc-lap/strategy-loop-20261028-r1/README.md), [bot 3](danh-gia-doc-lap/strategy-loop-bot3-20261028-r1/README.md) |
| P05 | Tham số cơ bản và điều chỉnh theo giá | `0x7500` / `0xe0c0` | Bot3 đã viết khối chuẩn bị và biên dịch0/0, so1.016/1.016ca thường/76giá trị từ cả thân gốc; dữ liệu dịch vụ được cấp; thêm18/18ca chia0 khớp lớp lỗi/dừng khi biên dịchbậtkiểmchia0, chưa so đủ trạng thái trước lỗi; còn lỗi/chỉ báo/tick/lịch và nơi gọi EA; [phạm vi](PHAN-TICH-CHUAN-BI-BOT-3.md). Bot1 đã dựng thân chuẩn bị `0x7500..0x831d`: 1.060/1.060 ca, 87 giá trị và thứ tự gọi; có lỗi chỉ báo/lấy giá, mảng khác nhau, NaN/vô cực. Thêm 12/12 ca khớp loại lỗi dừng chia 0/mảng ngắn, chưa so đủ trạng thái trước lỗi. Còn nối đầu vào và nơi gọi EA; [phạm vi](bot-cua-toi-1/phan-tich/chuong-trinh-chinh/preparation-complete-20261026-r1/SPEC-r2.md) |
| P06 | Điều chỉnh thêm và tạo biến thiên | Các nhánh trong `0x10f60` / `0x17f00`, `Randomization`, `Adjust*` | Bot1 đã viết khối 8 cấu hình; **432/432 ca MQL5/native khớp**, gồm NaN/vô cực, 7 mẫu, hạt giống và 4 ô điều chỉnh. Bot3 đã viết khối 31 trường, 11 mẫu và đúng thứ tự biểu thức; **2.106/2.106 ca gốc/MQL5 khớp** sau khi tách `native_6d2e4` khỏi `management_timeframe` (`0x6d324`), mã kiểm `07e41752...`; Đã so nối nạp cấu hình→chuẩn bị trong cùng bộ nhớ native: bot 1 có 432/432 ca (119 giá trị), bot 3 có 2.106/2.106 ca (124 giá trị). Lượt ghép ba bước mới đã chạy liên tục qua ghi chú/mã/đổi tiền và lời gọi chuẩn bị thật: bot 1 khớp 432/432 ca/127 giá trị, bot 3 khớp 2.106/2.106 ca/132 giá trị, thêm chuỗi UTF-16 đầy đủ và thứ tự dịch vụ. Bot 3 nối đúng hai trường cùng byte `1d6f28`. Đầu vào trước điểm đầu/dịch vụ vẫn được cấp; chưa chạy phần đánh giá, toàn bộ điều phối hoặc EA; [đặc tả](danh-gia-doc-lap/strategy-setup-20261027-r1/SPEC.md) |
| P07 | Dữ liệu thị trường và nến mới | `0xc30`, `0x18aa0` / `0xc30`, `0x20ef0`; `iTime`, `Bars`, tick | Đã so riêng nến H1 trước vòng chiến lược: 512/512 ca mỗi bot; có hai lần đọc và trạng thái đổi giữa lời gọi. Còn nối vào điều phối, kiểm thiếu dữ liệu, đổi nến/ngày và các khung nến khác; [phạm vi](danh-gia-doc-lap/strategy-hour-20261028-r1/README.md) |
| P08 | Tìm đỉnh/đáy làm mức giá | `0x32890`, `0x32ac0` / `0x3e040`, `0x3e270` | Đã so hai hàm; còn ghép đúng nơi gọi |
| P09 | Xác nhận mức chưa bị phá | `0x265a0`, `0x26960` / `0x31cd0`, `0x32090` | Đã so phần; còn điều kiện cấp tham số từ toàn bộ chiến lược |
| P10 | Chặn lệnh chờ gần mức dự kiến | `0x3c670`, `0x3c8d0` / `0x47380`, `0x475e0` | Đã so phần; còn ghép cùng giá đặt cuối cùng |
| P11 | Toàn bộ điều kiện cho phép vào | `0x18aa0` / `0x20ef0` | Bot1 đã dựng điều phối quản lý theo lần nhận giá/nến mới và đếm hai chiều:1.536/1.536ca, hai thân quản lý được cấp kết quả; [phạm vi](bot-cua-toi-1/phan-tich/chuong-trinh-chinh/management-router-20261026-r1/README.md). Bot3 đã dựng đoạn đổi nến gọi đủ hai chiều quản lý:384/384ca, thân quản lý được cấp kết quả trong lượt này; [phạm vi](bot-cua-toi-3/phan-tich/chuong-trinh-chinh/bar-gate-20261026-r1/README.md). Bot 3 thêm phần đầu đánh giá `20ef0..211ea/216e5`: 432/432 ca, 17 giá trị và chuỗi UTF-16/NULL, khớp thứ tự đọc thời gian/chọn mã/thông tin MQL; [phạm vi](bot-cua-toi-3/phan-tich/chuong-trinh-chinh/evaluator-prelude-20261027-r1/VERIFIED-HEAD.md). Bot 3 đã nối đầu đánh giá qua thông báo/kiểm phiên và cập nhật giá/lịch đến `212ff`: **1.594/1.594 ca**, so31giá trị và toàn bộ đối số/chuỗi/thứ tự dịch vụ; mã gốc chạy liên tục, dữ liệu dịch vụ được cấp; [phạm vi](bot-cua-toi-3/phan-tich/chuong-trinh-chinh/evaluation-prelude-complete-20261027-r1/README.md). Bot 1 đã so phần tương ứng `18aa0..18eb1`: **1.594/1.594 ca**, so30giá trị và đầy đủ dịch vụ/chuỗi; không có cờ người gọi DL của bot 3; [phạm vi](bot-cua-toi-1/phan-tich/chuong-trinh-chinh/evaluation-prelude-complete-20261027-r1/README.md). Đã nối đầu đánh giá qua vòng bổ sung mức dừng/chốt và thân sửa/gửi thật: **1.172/1.172 ca mỗi bot**, so đủ35trường/4chuỗi tại ranh giới và khi ra; bot3DL0 bỏ dọn lệnh chờ, dịch vụ được cấp; [phạm vi](danh-gia-doc-lap/evaluation-stops-20261027-r1/README.md). Bot3 đã nối bước dọn lệnh chờ trước bổ sung mức: **339/339 ca**, nguyên các thân xóa/sửa/gửi, đủ200ô bảng/35trường/4chuỗi; dịch vụ được cấp; [phạm vi](bot-cua-toi-3/phan-tich/chuong-trinh-chinh/evaluation-order-cleanup-20261027-r1/README.md). Còn ngữ cảnh nối sang quản lý, bảng nhánh đầy đủ cho từng chiến lược/chiều và EA  Bot1 đã dựng toàn vòng phát sinh lệnh mới `1ca24..1e94f`, nguyên thân khối lượng/tìm mức/nearby/ký quỹ/kiểm khối lượng/mở/gửi/lỗi: **168/168ca**,14.103dịch vụ, nguồn/bộ kiểm0/0; lượt ghép dùngvolume0/rút tiền tắt. Còn ghép trước/sau và toànEA; [phạm vi](danh-gia-doc-lap/entry-submission-20261027-r1/SPEC.md)  Bot3 đã dựng toàn vòng `26f9e..29c88`: **260/260ca**,23.556dịchvụ, nguồn/bộ kiểm0/0; [phạm viB3](danh-gia-doc-lap/entry-submission-bot3-20261027-r1/SPEC.md). Đã ghép liên tục NFP→hết vòng tạo lệnh cả hai: **175/175B1,267/267B3**,19.788/32.649dịchvụ, audit đúng cổng dừng/cùng nến/tin; [phạm vi ghép](danh-gia-doc-lap/continuous-trade-flow-20261027-r1/SPEC.md). Đã ghép từ sau quản lý qua bảng→vốn→khối lượng→chỉnh lệnh chờ→cổng môi trường/đầu ngày→tin→hết vòng tạo lệnh: **296/296caB1,392/392caB3**,34.310/49.511dịchvụ; năm chế độ khối lượng mỗi bot, tắt rút tiền; kiểm lại bảng297/324ca, tám bản biên dịch0/0. [Phạm vi](danh-gia-doc-lap/evaluation-active-flow-20261027-r1/README.md). Đã nối giá vào cùng MqlTick và mở giao diện quản lý dùng chung7nhóm trạng thái/9thiết lập: **352/352caB1,364/364caB3**, đặt sai các ô cũ để kiểm đọc nhầm; kiểm lại296/392ca luồng sau và107caNFP mỗi bot đều khớp; [phạm vi](danh-gia-doc-lap/evaluation-shared-state-20261027-r1/README.md). Đã ghép từ lệnh đầu evaluator qua phiên/giá/dừng-chốt/quản lý/bảng/vốn/tin tới hết tạo lệnh: **61/61caB1,57/57caB3**,5.844/5.339dịchvụ, nguyên thân con, thêm ca sát ngưỡng bắt lỗi nhánh mua. Kiểm lại quản lý352/364ca và giao diện điều phối1536/384ca đều khớp; [phạm vi](danh-gia-doc-lap/evaluation-prefix-join-20261027-r1/README.md). Đã nối thống kê/hiển thị cuối hàm và dọn bảng theo giờ: bot1 61/61, bot3 57/57 ca khớp; còn khởi tạo/thoát, điều phối ngoài, menu/tài nguyên và chạy cặp toànEA |
| P12 | Tính khối lượng và các chế độ rủi ro | `0x34780` / `0x3f900` | Đã dựng thân gọi MT5 trực tiếp, nối rút tiền/đổi tiền thật: bot1 **1.003/1.003 ca**, bot3 **1.039/1.039 ca**, đủ thứ tự đọc lại/chuỗi thông báo/trạng thái trước dịch vụ và toàn mảng; thêm5/6ca chia0 dừng đúng và chuỗi dịch vụ trước lỗi khớp. Bốn bản biên dịch0/0. Giữ NaN đúng MAXSD/MINSD và đọc lại chỉ số mảng khi ghi. Còn ghép các giá trị/ngữ cảnh từ chương trình chính, trạng thái sát lỗi sau dịch vụ cuối và EA; [phạm vi](danh-gia-doc-lap/volume-runtime-20261027-r1/SPEC.md) |
| P13 | Đổi tiền tài khoản và cặp giá | `0x36220`, `0x47d20` / `0x8300`, `0x41780` | Đã so công thức hai chiều khi tên tiền được cấp. Đã dựng riêng đoạn ghi chú/mã nhận diện/đổi tiền trước chuẩn bị: bot 1 khớp 760/760 ca, bot 3 khớp 1.818/1.818 ca, gồm thứ tự đọc lại tiền tài khoản, JPY/YEN chung điều kiện, CHF lặp của bot 1 và đổi tiền hai lần của bot 3. Thêm 2/3 ca chia 0 dừng đúng loại lỗi, chưa so đủ trạng thái trước lỗi. Còn nạp đuôi mã lúc khởi tạo và nối toàn bộ đường gọi; [bot 1](bot-cua-toi-1/phan-tich/chuong-trinh-chinh/strategy-context-20261027-r1/SPEC.md), [bot 3](bot-cua-toi-3/phan-tich/chuong-trinh-chinh/strategy-context-20261027-r1/SPEC.md) |
| P14 | Vốn cao nhất, rút tiền và lưu trạng thái | `0x173f0`, `0xc30` / `0x1fd00`, `0xc30` | Đã so cập nhật/ghi-đọc, tên mục và nạp lại trong đoạn khởi tạo; còn ghép toàn bộ, mã lỗi/thông báo và kiểm cùng tài khoản |
| P15 | Kiểm khối lượng hợp lệ và ký quỹ | `0x3bfe0`, `0x3cb30`, `0x457d0` / `0x46ca0`, `0x47840`, `0x53670` | Đã so kiểm ký quỹ và dựng kiểm khối lượng hợp lệ: 1.834 ca mỗi bot, gồm 27 lần dừng vì chia 0 thật. Còn ghép EA, lỗi dữ liệu thực và đuôi số thông báo; [bằng chứng](PHAN-TICH-KHOI-LUONG-HOP-LE-BOT-1-3.md) |
| P16 | Tạo/gửi yêu cầu giao dịch | `0x950`, `0x2e6d0`, `0x32dd0` / `0x950`, `0x3bb10`, `0x3e580` | Đã dựng chọn cách khớp (3.096 ca), chuẩn bị (1.607 ca), gửi/thông báo (1.201 ca), ghép tạo yêu cầu qua gửi (1.687 ca), hàng đợi/thử lại (374 ca). Đã so chung hàng đợi→tạo→gửi→thông báo 818 ca mỗi bot, cả chương trình MQL5 và máy đo quá khứ. Bot1 thêm đoạn sau giá cơ sở đến đặt lệnh:416/416ca, mã gốc/MQL5 cùng mã kiểm `06b446ad...`; Bot3 thêm đoạn tương ứng 332/332ca, mã kiểm `318d545d...`. Thuộc tính/kết quả/lỗi gửi được cấp; còn nơi giao dịch và ghép EA; [phạm vi](PHAN-TICH-CHUOI-DAT-LENH-BOT-1-3.md). |
| P17 | Quét, nhận dạng và đếm lệnh/vị thế | Các hàm nhóm `0x2f5c0..0x32ce0` / `0x3ca00..0x3e490`, bot 3 `0x47330` | Đã dựng năm hàm đếm/dọn bảng/giới hạn: bot 1 khớp 307 ca, bot 3 215 ca cả chương trình MQL5 và máy đo quá khứ. Đã dựng thêm quét/hủy mua-bán2f5c0/2f7e0 và3ca00/3cc20: **698/698ca mỗi bot** qua nguyên thân hủy/gửi, giữ thời điểm chụp giá/đọc khoảng cách và các ô đổi giữa dịch vụ, nguồn/bộ kiểm0/0; [phạm vi mới](danh-gia-doc-lap/pending-distance-20261027-r1/SPEC.md). Còn trạng thái chọn/tài khoản thực, nơi gọi và các hàm còn lại; [phạm vi](PHAN-TICH-QUET-LENH-BOT-1-3.md) |
| P18 | Sửa/hủy lệnh chờ và vùng cấm sửa | `0x30320`, `0x34150`, `0x32110`, `0x325b0` / `0x32450`, `0x3d650`, `0x3da90`, `0x3dd60` | Đã dựng hủy một vé (964 ca), ghép hai hàm chọn vé mua/bán qua hủy/gửi và dọn bảng/thông báo (2.522 ca mỗi bot); khớp mã gốc/MQL5/máy đo quá khứ. Truy vấn/kết quả gửi được cấp. Bot3 đã dựng vòng tạo lại lệnh sau thay đổi khối lượng22a59..235f7: **278/278ca**, các thân xóa/mở/gửi nguyên,200ô bảng/35trường/4chuỗi và dịch vụ; đầu ra tính khối lượng được cấp, còn cổng/quản lý phía trước; [phạm vi](bot-cua-toi-3/phan-tich/chuong-trinh-chinh/pending-resize-20261027-r1/README.md). Bot1 đã dựng vòng tương ứng1a817..1b317: **278/278ca**, nguyên các thân xóa34150/mở32dd0/gửi950,8ô khối lượng và200ô bảng; [phạm vi](bot-cua-toi-1/phan-tich/chuong-trinh-chinh/pending-resize-20261027-r1/README.md). Cổng vốn đã được so riêng: **973/973ca thường +6/6ca chia0 mỗi bot**, giữ đúng bot1 ghi mốc và bot3 không ghi; [phạm vi](danh-gia-doc-lap/resize-balance-gate-20261027-r1/README.md). Đã nối liên tục cổng→khối lượng/rút tiền/đổi tiền→tạo lại lệnh qua các thân xóa/mở/gửi: **316/316ca mỗi bot +2/2ca chia0 mỗi bot**, giữ chung chỉ số/mảng, mốc vốn và toàn bộ trạng thái; không cấp sẵn đầu ra khối lượng, hai bản nguồn/bộ kiểm0/0; [phạm vi ghép](danh-gia-doc-lap/resize-flow-20261027-r1/SPEC.md). Còn phía trước/sau chuỗi, toàn bộ sửa lệnh, dữ liệu/trạng thái chọn tài khoản thực, lỗi cấp bộ nhớ, nơi gọi và toàn EA; [phạm vi](PHAN-TICH-HUY-LENH-CHO-BOT-1-3.md) |
| P19 | Hết hạn thật và tự quản lý hết hạn | Tham số ở `0x7500` / `0xe0c0`, nơi dùng trong chiến lược | Đã so cách tính thời hạn; chưa toàn bộ việc hủy khi đến hạn |
| P20 | Dừng lỗ/chốt lời sau khớp | `0x271f0`, `0x2abc0`, hàm sửa `0x26d20` / `0x32f60`, `0x37590`, hàm sửa `0x32a90` | Đã dựng hàm sửa dừng lỗ/chốt lời theo vé: 1.596 ca mỗi bot khớp mã gốc/MQL5/máy đo quá khứ (83 dừng, 33 chọn vé thất bại, 1.480 gửi; 196/196 lệnh máy); tổng kiểm từ chối 22 kiểu dữ liệu sai. Bot 1 đã kiểm thêm lát đầu quản lý: 340 ca đọc/lọc, 266 ca bảng 100 vé/giá mở, 924 ca bắt đầu dừng ảo; cả ba khớp và biên dịch sạch. Bot 3 đã kiểm hai lát bảng giá mở: 190/190 ca; thêm 636/636 ca phần đầu đọc/lọc, dừng/chốt và ba nhóm nến, có đối chứng CPU cho hai NaN; [phạm vi mới](PHAN-TICH-QUAN-LY-BOT-3-20261025.md). Các số này chưa phải hai hàm quản lý hoàn chỉnh; còn các nơi gọi cần ghép toàn luồng, nhánh dời dừng còn lại, giá trị truyền vào, cả hai chiều, đặt sau khớp và kết quả tài khoản thật; [phạm vi](PHAN-TICH-SUA-VI-THE-BOT-1-3.md) |
| P21 | Dời dừng lỗ/chốt lời, hòa vốn, phục hồi theo thời gian | Cùng hai hàm quản lý vị thế và các UseHL/AdjustTrail | Bot1 đã sửa vé đầu0 với cờ bắt buộc:352/352ca mỗi ngữ cảnhfalse/true và352/352chuỗi nơi gọi thật; đã chốt hàm ngữ cảnh cờ nhánh nến mới bằng **3.628/3.628ca** chạy liên tục từ đầu evaluator tới test vé0 trong thân quản lý, gồm16vị trí ngăn xếp và byte vào0/70; còn nối trạng thái nguồn và chứng minh mọi đường từ hàm điều phối; [phạm vi](bot-cua-toi-1/phan-tich/chuong-trinh-chinh/first-zero-caller-20261027-r1/README.md). Bot 1 giữ bộ 924 ca ba nhánh ảo/bước đầu và 36 ca ghép kiểm đóng thật; thêm 1.260/1.260 ca kết thúc nhánh ảo, gồm cờ có sẵn, cao/thấp, khóa/bộ đếm, bảng 1.500 ô với vé ở đầu/giữa/cuối/trùng/không khớp. Bot 3 có 560/560 ca ba nhánh ảo, 424/424 cập nhật chốt, 1.304/1.304 cao/thấp và khóa/bộ đếm, 296/296 lưu hai bảng; các hàm đóng được chặn trong các bộ mới. Nhánh dừng thật theo thời gian bot 1 và bot 3 đạt 492/492 ca mỗi bot phần tính/gọi sửa, chặn khối báo lỗi. Bot 1 đã so ba khối dời dừng theo khoảng giá/kiểm trượt giá/ghi bảng do Claude viết:1.246/1.246ca, có thân báo lỗi, còn chặn sửa/đóng. Cả sáu phần thật gồm cao/thấp/khóa lời/bộ đếm đã khớp2.290/2.290ca, biên dịch0/0; Bot1 đã ghép vòng quản lý mua/bán, biên dịch0/0 và so352/352ca từ đầu đến trả về, có nhiều vị thế/đổi chế độ; đã chạy thêm thân hàm bảng/sửa/kiểm đóng/đóng/chọn khớp/gửi trong cùng352/352ca và so29trường, dữ liệu MT5/kết quả gửi vẫn được cấp, chưa nối EA; [vòng mới](PHAN-TICH-GHEP-QUAN-LY-BOT-1.md). [bằng chứng](bot-cua-toi-1/phan-tich/dong-vi-the/management-real-six-20261026-r1/README.md). Bot 3 thêm 994/994 ca chốt lời thật mua/bán, chặn sửa/đóng/báo lỗi; [phạm vi mới](PHAN-TICH-NHANH-THAT-BOT-1-3.md). Bot 3 thêm 2.290/2.290 ca sáu khối thật, gồm thân báo lỗi; đã ghép nguồn toàn quản lý, biên dịch0/0 và so364/364 ca cả hai parent từ đầu đến trả về, gồm nhiều vị thế/đổi mode/lỗi; bốn hàm bảng và toàn bộ hàm sửa/kiểm đóng/đóng/chọn khớp/gửi đã chạy thân thật364/364ca, so31trường, dịch vụ MT5 vẫn được cấp dữ liệu, chưa ghép EA; [phạm vi mới](PHAN-TICH-GHEP-QUAN-LY-BOT-3.md). Còn ghép toàn chuỗi, nhánh thật khác, nơi gọi, lỗi và toàn EA; [phạm vi mới](PHAN-TICH-KET-THUC-AO-BOT-1-3.md) |
| P22 | Dừng/chốt ảo và chờ chuyển thành lệnh thật | `0x3d200`, `0x3d5a0`, `0x3d640`, dọn `0x18790` / `0x47f10`, `0x482b0`, `0x484c0`, `0x48560` | Bot 1 có nguồn bốn hàm: 220/220 ca thường khớp mã gốc/MQL5/máy đo quá khứ và hai ca lỗi mảng chạy thật khớp trạng thái; biên dịch 0 lỗi/cảnh báo. Bot 3 có nguồn năm hàm: 291/291 ca thường khớp cả ba cách chạy, hai ca lỗi mảng khớp loại lỗi/trạng thái, biên dịch 0/0; xem bot-cua-toi-3/phan-tich/dong-vi-the/virtual-stops-20261025-r1/final-verification.json. Đã ghép thêm đầu nhánh ảo bot 3: 272/272 ca khớp native/MQL5 với hàm con được cấp trả lời; cùng 424 ca cập nhật chốt tạo bộ 696/696. Còn ghép hàm con thật, mọi khả năng cấp phát, lỗi tài khoản thật, khởi động lại và toàn EA; [phạm vi](PHAN-TICH-QUAN-LY-BOT-3-20261025.md) |
| P23 | Đóng vị thế và xóa theo bộ lọc | `0x2fa00`, `0x2fce0`, `0x3d010`, `0x22c40` / `0x3ce40`, `0x3d220`, `0x47d20`, `0x2e370` | Đã ghép quét mua/bán qua kiểm điều kiện, đóng, chọn cách khớp, gửi và thông báo: lượt r3 khớp 4.600 ca mỗi bot (2.300 mỗi chiều) ở mã gốc/MQL5/máy đo quá khứ, gồm trạng thái trước/sau dịch vụ và hai ca đổi dữ liệu sau lần kiểm đóng đầu; bốn bản sai cố ý bị từ chối. Đã nối hai ô giá với vùng dữ liệu giá gần nhất. Còn nơi/thời điểm gọi, mọi đường nạp/ghi giá/ngưỡng, mọi tổ hợp cách khớp, trạng thái chọn/mã lỗi tài khoản thật, lỗi cấp bộ nhớ và toàn EA; [phạm vi](PHAN-TICH-CHON-VI-THE-DONG-BOT-1-3.md) |
| P24 | Giới hạn lỗ ngày/tổng và vốn | `0x10f60`, `0x18aa0`, `0x1efa0` / `0x17f00`, `0x20ef0`, `0x2a1c0` | Đã dựng toàn hàm tổng hợp lịch sử theo từng chiến lược và bộ lưu/sắp xếp/tìm mã: **270/270 ca mỗi bot +4/4 nhánh lỗi dãy mỗi bot**, có gọi liên tiếp chung bộ lưu, kiểu số và phản hồi MT5 đo được; ba phép cộng đối chiếu bằng CPU thật sau khi phát hiện khác biệt NaN của bộ mô phỏng. [Bằng chứng](danh-gia-doc-lap/strategy-history-20261028-r1/README.md). Đã dựng thêm toàn nhánh lỗ ngày, gồm đặt lại ngày/đỉnh vốn, đọc lịch sử và đóng/xóa/gửi: **330/330 ca mỗi bot**, **4.428 dịch vụ mỗi bot**, **1.193 phép số học CPU thật mỗi bot**; hai cách xử lý sai cố ý mỗi bot bị phát hiện. [Bằng chứng lỗ ngày](danh-gia-doc-lap/daily-loss-20261028-r1/README.md). Còn ghép điều phối đầy đủ, khởi tạo và chạy cặp toàn EA |
| P25 | Giờ giao dịch, thứ Sáu và phiên của nơi giao dịch | Hàm chiến lược, các hàm giờ, chuỗi `[SESSIONS]` | Đã ghép tin→đóng cuối tuần qua thân đóng/hủy/gửi thật: **406/406ca mỗi bot**, so15.361/15.736lần gọi dịch vụ, đủ thứ tự đặt cờ khác nhau B1/B3; nguồn/bộ kiểm0/0. Đã ghép thêm nhánh lưu/hủy khi chênh lệch cao: **640/640ca mỗi bot**, so18.434/18.809dịch vụ và500ô bảng, nguồn/bộ kiểm0/0; [phạm vi](danh-gia-doc-lap/high-spread-20261027-r1/SPEC.md). Đã ghép thêm đặt lại lệnh từ bảng qua mở/chọn khớp/gửi/thử lại/báo lỗi: **801/801ca mỗi bot**, so19.260/19.635dịch vụ, nguồn/bộ kiểm0/0; [phạm vi](danh-gia-doc-lap/spread-restore-20261027-r1/SPEC.md). Đã ghép thêm đếm/xóa khi vượt số lệnh chờ: **989/989ca mỗi bot**, so20.220/20.595dịch vụ, nguồn/bộ kiểm0/0; [phạm vi](danh-gia-doc-lap/news-orders-20261027-r1/SPEC.md). Đã ghép cổng vào/timestamp/mức trên-dưới: **1.128/1.128ca mỗi bot**, so22.551/22.926dịch vụ, giữ đọc lại symbol/giá/phạm vi và chỉ số, nguồn/bộ kiểm0/0; [phạm vi](danh-gia-doc-lap/entry-level-cache-20261027-r1/SPEC.md). Còn phát sinh lệnh/thống kê cùng nến/hiển thị và toànEA; [phạm vi](danh-gia-doc-lap/news-friday-20261027-r1/SPEC.md). Còn các mốc/đổi ngày/lịch phiên ngoài phạm vi này |
| P26 | Giờ UTC và đổi giờ theo mùa | `0x17840`, `0x17d20` / `0x7e20`, `0x20150` | Đã so cả nguồn có hàm kiểm và bản biên dịch gọi MT5 trực tiếp, 4.737 ca mỗi bot khớp kết quả/thứ tự gọi; [bằng chứng và giới hạn](PHAN-TICH-GIO-MUA-HE-BOT-1-3.md). Còn giờ sát biên năm xa, các kiểu lỗi, thứ tự khởi tạo và ghép EA; UTC/HTTP/nhập tay vẫn còn |
| P27 | NFP, lãi suất và CPI | Nhóm `0x61b0..0x7310` / `0x6ad0..0x7c30`, chuỗi lỗi/lịch | Phép kiểm số học cũ1.620ca chưa phủ tràn phút32bit. Đã sửa độ rộng phép nhân và dựng toàn selector với nhãn/đọc giờ thật: **961/961ca mỗi bot**, gồm946ca kiểm lại hàm số học; đủ tác dụng phụ giữa dịch vụ và0lỗi/0cảnh báo; [phạm vi mới](danh-gia-doc-lap/news-selector-20261027-r1/SPEC.md). Đã dựng tìm lịch NFP61b0/6ad0: **1.916/1.916ca mỗi bot +8/8ca mảng thiếu mỗi bot**, so mã lỗi và dịch vụ, cả4tổ hợp cờ mảng; mã dự phòng/thứ tự giữ nguyên, dữ liệu lịch được cấp, nguồn/bộ kiểm0/0; [phạm vi NFP](danh-gia-doc-lap/nfp-calendar-20261027-r1/SPEC.md). Đã ghép nguyên nhánhNFPgồm lịch/bảng dự phòng/giờ/hủy chờ/đóng/gửi: **107/107tình huống mỗi bot**, so3.723lần gọi dịch vụ,42lần gửi và17lần thân đóng mỗi bot; trạng thái dùng chung, không đặt lại giữa hàm, mã/bộ kiểm0/0; [phạm vi ghép NFP](danh-gia-doc-lap/nfp-filter-20261027-r1/SPEC.md). Đã dựng thêm lấy lịch IR/CPI: **490/490ca +16/16ca lỗi mảng mỗi bot**, đúng điều kiệnCPIvà nhánh5401chỉ có ởIR, dữ liệu/mã lỗi dịch vụ được cấp, nguồn/bộ kiểm0/0; [phạm vi](danh-gia-doc-lap/remaining-news-calendars-20261027-r1/SPEC.md). Đã ghép NFP→IR→CPI→chọn lịch với trạng thái dùng chung: **133/133ca mỗi bot**, so**10.243lần gọi dịch vụ mỗi bot**, mã trực tiếp/bộ kiểm0/0; [phạm vi ghép](danh-gia-doc-lap/news-pipeline-20261027-r1/SPEC.md). Còn trực tuyến, lỗi cấp phát, khởi tạo đầy đủ và toàn chương trình chính; [phạm vi](PHAN-TICH-CHAN-TIN-BOT-1-3.md) |
| P28 | Lịch sử/tệp dữ liệu tin | Bot 3 có chuỗi `newshist.csv`, `news.csv` tại phần khởi tạo/hủy | Cần xác định đường đọc thật, nhánh có sử dụng và dữ liệu đi kèm; chưa khẳng định tính năng đang bật |
| P29 | Bảng thông tin, nhãn và thao tác biểu đồ | `0x8320`, `0xe1b0`, `0xffb0`, `0x45b70`, `0x47740` / `0xef40`, `0x14fa0`, `0x16e80`, `0x53a10`, `0x555e0` | Đã dựng toàn hàm cập nhật chữ/lãi lỗ mở `e1b0`/`14fa0`: **297/297caB1,324/324caB3**, gồm13.357lời gọi dịchvụ/UTF-16/mọi chếđộ/trạngthái sau dịchvụ; bốn bản biên dịch0/0. [Phạm vi](danh-gia-doc-lap/open-status-panel-20261027-r1/README.md). Đã đối chiếu thống kê lịch sử: bot1 222/222, bot3 243/243 ca, gồm vòng deal và định dạng chữ; đã dựng toàn hàm tạo bảng `0x8320..0xe1ae` / `0xef40..0x14f98`, **170/170 ca B1,179/179 ca B3**,213.322/248.042 lời gọi; đủ ô, vị trí, màu, cỡ chữ, tin và các nhánh. Bảng dựng thật có45/50đối tượng,8/9hàng; đã xem ảnh, chữ tiêu đề ô bị cắt trong bộ cài đặt thử. Kiểm lại87/94tệp ghép đều0lỗi/0cảnh báo. [Phạm vi mới](danh-gia-doc-lap/panel-create-20261028-r1/README.md). Còn đối ảnh gốc, sự kiện thao tác biểu đồ và ghép toànEA |
| P30 | Điều kiện tài khoản/dùng chương trình và HTTP phụ | `0x5880`, `0x3d6c0`, `0x4d260` / `0x61a0`, `0x485e0`, `0x55bc0` | Cần phân biệt điều kiện giao dịch với kiểm quyền dùng; không sửa để vượt khóa/giới hạn |
| P31 | Thông báo, mã lỗi, thử lại và bộ nhớ | Hàm gửi/định dạng, các hàm phụ trợ đầu bảng | Đã dựng/so thông báo gửi (1.201 ca), hàm đổi mã lỗi/tăng đếm (5.826 ca), thử lại hàng đợi (374 ca), chuỗi ghép đầy đủ (818 ca mỗi bot). Còn thông báo/thử lại ở các phần khác, lỗi cấp bộ nhớ/CPU và dọn khi dừng; [chuỗi ghép và giới hạn](PHAN-TICH-CHUOI-DAT-LENH-BOT-1-3.md) |
| P32 | Cài đặt và tài nguyên nguyên bản | EX5 gốc, 72/80 dòng đã nối và đọc trên cửa sổ, bảy menu đã mở | Còn kiểu khai báo/phạm vi nhập, ký tự nhãn bị ẩn, hình/tài nguyên và bảng thông tin khi bot chạy |
| P33 | So toàn bộ và bàn giao | Các bằng chứng thành phần hiện có | Đã sửa và so **68/69 giá trị nối** với gốc: **432/432 ca bot 1, 2.106/2.106 ca bot 3**; dừng trước phần đánh giá. Đầu khởi tạo so cờ và thứ tự dịch vụ **1.600/1.600 ca mỗi bot**, với kết quả quyền được cấp. Kiểm giữ trạng thái khi thiếu dữ liệu dùng khối đánh giá giả. [Phạm vi](danh-gia-doc-lap/preparation-bridge-20261028-r2.md). Chưa có EA chính; còn khởi tạo/sự kiện, kiểm quyền dùng, tài nguyên/giao diện và chạy cặp toàn EA |

Đoạn đầu bộ điều phối đã có nguồn `BotNDispatchGate.mqh`: **640/640 ca
mỗi bot**, **1.159 dịch vụ mỗi bot**, đúng bit cờ, tràn64, nến mới bỏ
cờ dừng và các lần đọc lại; hai bản sai cố ý mỗi bot bị phát hiện.
Chỉ tới trước cờ hoạt động/kiểm quyền dùng, chưa là toàn bộ điều phối.
[Bằng chứng](danh-gia-doc-lap/dispatch-gate-20261028-r1/README.md).

## Điều kiện để bắt đầu từng phần và để chốt toàn bộ

Ngày 29/10: bot 1 đã nối chọn mã giá, thân dọn bảng và 8 cổng
chiến lược: **856/856 ca**, không đặt lại dữ liệu/thanh ghi giữa
các phần. Còn tám thân chiến lược trong phép kiểm nối, đánh giá
trực tiếp, phần sau vòng và toàn EA.
[Bằng chứng](danh-gia-doc-lap/tick-dispatch-bot1-20261029-r1/README.md).
Phép kiểm tiếp theo chạy nguyên nạp cấu hình/ngữ cảnh/chuẩn bị và
thống kê qua nhiều chiến lược: **88/88 ca**, 457 lần chuẩn bị thật.
Đã nối thêm nguyên thân lịch sử/sắp xếp: **27/27 ca**, 208 lần
chuẩn bị và 18.942 lời gọi lịch sử. Còn thân đánh giá và ghép với
đoạn chọn mã/dọn bảng trong cùng lượt.
[Bằng chứng chuẩn bị](danh-gia-doc-lap/real-setup-loop-bot1-20261029-r1/README.md),
[lịch sử thật](danh-gia-doc-lap/real-history-loop-bot1-20261029-r1/README.md).
Thân đánh giá được kiểm lại bằng trạng thái gốc giữ nguyên:
**57/57 ca**, 13.606 lời gọi; không ghi cờ quyền hoặc vào helper
quyền. Chưa nối với vòng chuẩn bị/lịch sử trong cùng lượt.
[Nguồn trạng thái và hàng rào kiểm](danh-gia-doc-lap/observed-evaluation-bot1-20261029-r1/README.md).
Bot 3 đã nối đổi giờ/chọn tần suất với ngữ cảnh `0x3840..0x4580`,
chạy cả thân mùa hè/đổi tiền: **344/344 ca**, 18.982 lời gọi/thông báo.
Còn chuẩn bị đầu, phần sau và phép kiểm các nhánh lỗi khi đã nối.
[Bằng chứng](danh-gia-doc-lap/startup-selection-live-bot3-20261029-r1/README.md).
Đoạn giữa bot 3 `0x458e..0x574c` đã khớp **315/315 ca**; nối với
đuôi tới `0x5f34` khớp **569/569 ca**, dùng chung 130 trường và
2.800 ô. Đã thêm thân chuẩn bị đầu từ `0x4580` tới trả về:
**233/233 ca**, 234 trường, dãy chỉ báo; thêm 3 ca lỗi dừng riêng.
Còn phần trước, hai thân tìm mức, ba thân bảng và các nhánh lỗi khác.
[Bằng chứng phần nối](danh-gia-doc-lap/startup-post-preparation-bot3-20261029-r1/README.md).
[Bằng chứng chuẩn bị đầu](danh-gia-doc-lap/startup-preparation-flow-bot3-20261029-r1/README.md).
Đã nối thêm ngữ cảnh từ `0x3ce6` tới trả về: **531/531 ca**, 248
trường, dãy chỉ báo/2.800 ô. Đã nối cả đoạn đổi giờ/chọn tần suất
từ `0x3840`: **224/224 ca**, 274 trường; nguyên thân mùa hè/đổi tiền
chạy trong cùng lượt. Đã nối tài khoản/lịch dự phòng từ `0x1279`:
**108/108 ca**, 283 trường và 3.700 ô bảng/lịch. Đã nối phần lấy
lịch tin từ `0xd60`: **254/254 ca**; thêm ba thân lịch thật:
**158/158 ca**; thêm hai thân tìm điểm vào/kiểm lệnh chờ gần giá:
**85/85 ca**, 284 trường. Thêm cả ba thân bảng trong cùng luồng:
**56/56 ca**, 85.375 lời gọi. Còn ảnh bảng, quyền dùng hợp lệ,
các nhánh lỗi và toàn EA.
[Bằng chứng bảng nối](danh-gia-doc-lap/startup-real-panels-bot3-20261029-r1/README.md).
[Bằng chứng lịch/điểm vào nối](danh-gia-doc-lap/startup-news-entry-bot3-20261029-r1/README.md).
[Bằng chứng ngữ cảnh nối](danh-gia-doc-lap/startup-context-flow-bot3-20261029-r1/README.md).
[Bằng chứng phần chọn nối](danh-gia-doc-lap/startup-selection-flow-bot3-20261029-r1/README.md).
[Bằng chứng tài khoản nối](danh-gia-doc-lap/startup-account-flow-bot3-20261029-r1/README.md).

P30 tiếp tục bằng phân tích tĩnh toàn luồng. Không dùng cờ/tài khoản/
trạng thái cấp quyền giả lập để chạy phần bảo vệ. Chưa xác nhận đầy
đủ nguồn quyền hợp lệ; xem [ranh giới và lệnh đã chốt](danh-gia-doc-lap/authorization-boundary-20261029-r1.md).

P30 có bằng chứng mới cho cây số tài khoản bot 1: chứng minh từ
lệnh máy đủ 1.075 giá trị cho phép trên toàn miền 64 bit; kiểm thêm
5.000 đầu vào với hàm gốc, không sai khác. Bản trích C thiếu 47 giá
trị, đã được thay bằng dữ liệu đã kiểm trong thư mục riêng. Còn
226 cặp chuỗi, hàm quyền dùng bên ngoài và nhánh mạng/dự phòng;
không đánh dấu hoàn tất P30.
[Bằng chứng](danh-gia-doc-lap/authorization-login-tree-20261028-r1/README.md).

Trước khi viết một phần, phải đi từ hàng tương ứng đến toàn bộ các hàm
và nhánh liên quan, chỉ rõ đầu vào/đầu ra, điều kiện kích hoạt, thứ tự
và trường hợp lỗi. Chỗ chưa chốt được vẫn nằm trong danh sách, không
được thay bằng luật dễ viết hơn. Bảng này phải cập nhật cùng mã nguồn.

Trước bàn giao, phải kiểm toàn bộ các dòng cài đặt: tên, nhóm, kiểu,
thứ tự, giá trị mặc định, các lựa chọn và tác dụng thật. Phải kiểm cả
bảng hiển thị, trạng thái sau khởi động lại và lỗi; cùng tổng lời/lỗ
không đủ. Mã trung gian C không được gọi là nguồn MQL5 gốc.

Các lượt mới đã có Claude Opus 5.5 `max` kiểm phần chọn chiến lược,
phân tích giờ theo mùa và bảng dừng ảo; kết quả và kết luận sau đối
chiếu được lưu ở `danh-gia-claude/`. Không dùng lời nhận xét thay cho
phép so với mã gốc. Lượt mới bật thêm `ultracode` cho phần khó;
[biên nhận cấu hình](danh-gia-claude/cau-hinh-20261024/receipt.json).
Lượt kiểm phương pháp cài đặt bị Claude từ chối với nhãn `[cyber]`;
[biên nhận](../.local/bot1-3-inputs-20261023/claude-method-review/run.json).
Không dùng phản hồi này làm xác nhận độc lập.

Lượt giao khối điều phối bot 1 `0x10f60` mới cũng bị Claude từ chối
với nhãn `[cyber]`, chưa có tệp triển khai hoặc đánh giá:
[biên nhận](danh-gia-claude/bot1-coordinator-20261025-r1/receipt.json).
Không đổi cách hỏi hoặc đổi phiên để vượt chặn; phần này vẫn chưa đạt.

Lượt giao hai hàm quản lý vị thế bot 1 `0x271f0` / `0x2abc0` cũng
bị Claude từ chối trong phản hồi cuối; không có phân tích hoặc mã mới:
[biên nhận](danh-gia-claude/bot1-position-management-20261025-r1/receipt.json).
Claude nêu nghi ngờ quyền sở hữu và nói không nhận khôi phục bot 1/3;
đây là nhận định của Claude, không phải kết luận đã được Codex xác minh.
Đã tách trước đủ hai thân hàm, 5.621 lệnh máy; chưa xem là đã phân tích
hoàn tất hoặc kiểm đúng hành vi. Ngày 25/10/2026, người dùng xác nhận
Codex trực tiếp làm phần Claude từ chối; Claude làm các phần còn nhận.
Codex tiếp tục phân tích hai hàm quản lý trước khi viết nguồn tương ứng.
Các lát đã đủ mô tả được ghi riêng và kiểm độc lập trong
`bot-cua-toi-1/bang-chung/kiem-quan-ly-vi-the/`; không dùng chúng để
gọi hai hàm quản lý hoàn chỉnh.

Hai lượt P11/P16 mới bị Claude từ chối sau khi nối lại phiên đã dừng;
không có phân tích độc lập từ hai lượt này. Đã lưu phản hồi ở
`danh-gia-claude/p11-bot1-ultracode-20261024-r2/` và
`danh-gia-claude/order-request-ultracode-20261024-r2/`; không yêu cầu
đổi cách hỏi để vượt chặn. Phép so mới do mình thực hiện trực tiếp.

## Các điểm phân tích còn mở

- Đã nối địa chỉ gọi ngoài trực tiếp còn thiếu bằng nguồn đối chứng.
  Các mã điều phối và lời gọi gián tiếp vẫn phải kiểm; hết địa chỉ trực
  tiếp chưa có nhãn không có nghĩa đã hiểu toàn bộ lời gọi.
- Chưa có bằng chứng đủ cho mọi sự kiện và nhánh ngoài điều kiện chụp.
- Các `.set` hiện có không được dùng thay cho mặc định của tác giả.
- Kiểm thử riêng thành phần không chứng minh menu, toàn bộ chiến lược,
  tất cả tài nguyên hoặc toàn bộ EX5 đã được phục hồi.

Đã dùng lại phép đối chứng có mã nguồn trên đúng bản máy MT5 để nối thêm lời chờ và các mã gọi tạo ATR/đối tượng/ghép chuỗi. [Bằng chứng](ban-do-bot-1-3/luot-20261023-r3/api-calibration.json).

Công cụ: `cong-cu/lap-ban-do-bot-1-3.py`. Lượt `r5` thêm đối chứng lời
gọi, bằng chứng menu và phần nạp vốn đã dựng; giữ các lượt cũ. Lượt `r2` chỉ quét những địa
chỉ thực sự được gọi, đã loại các phép ép con trỏ `0/1` bị lượt `r1`
đếm nhầm là địa chỉ hàm. Lượt `r3` sửa mô tả các hàm tin theo chuỗi và lời gọi thực tế, thêm bằng chứng đối chứng API. Các lượt được giữ để kiểm lại cách lập danh sách.

Lượt `luot-20261024-r6` nối thêm nguồn và bằng chứng giờ theo
mùa, khối lượng hợp lệ, chọn cách khớp và chuẩn bị yêu cầu. Đã sửa mô
tả `0x2e6d0/0x3bb10`: đó là xử lý hàng đợi 100 lệnh chờ, không phải
chỉ tạo trường yêu cầu. Mã thao tác 2 đã nối với `Print` bằng chương
trình có nguồn. Các lượt cũ giữ nguyên, không sửa lại bằng chứng.

Lượt `luot-20261024-r7` nối thêm hàm gửi, bốn hàm thông báo
và chuỗi ghép tạo yêu cầu qua gửi. Đã sửa tên mô tả: bảng hàng đợi
ghi kết quả 0/1 thay vì vé; hàm `0x26060/0x31790` đổi loại lệnh,
`0x26360/0x31a90` định dạng giá, `0x336d0/0x3ee80` đổi mã lỗi.

Lượt `luot-20261024-r8` nối thêm nguồn/bằng chứng hàng đợi 100 lệnh,
thử lại và nội dung mã lỗi. Lượt `luot-20261024-r9` nối thêm
phép so chung hàng đợi→tạo→gửi→thông báo cho chín hàm của mỗi bot.
Còn kết quả nơi giao dịch, toàn EA và các giới hạn CPU/bộ nhớ;
không đánh dấu hai hàng P16/P31 hoặc toàn bộ bot là hoàn tất.

Lượt `luot-20261024-r10` nối thêm năm hàm quét/đếm/dọn bảng/
giới hạn và phép so chuỗi đặt lệnh r3 đã sửa kiểm số đối số thông báo
theo nhận xét Claude. Phần hủy đang ở bước phân tích; chưa có EA đầy đủ.

Lượt `luot-20261025-r3`: công cụ chỉ đổi bằng chứng của bốn
hàm quét/chọn vị thế sang lượt `position-selection-20261025-r3` (4.600
ca mỗi bot) và máy đo quá khứ `engine-position-selection-bN-r3`. Các
lượt cũ, gồm `luot-20261025-r1/r2`, giữ nguyên.

Lượt hiện hành `luot-20261025-r4`: công cụ nối bằng chứng hàm sửa vị
thế `0x26d20` / `0x32a90` (lượt `position-modify-20261025-r1`, máy đo
quá khứ `engine-modify-bN-r1`, nơi gọi `modify-callers-20261025-r1` và
[tổng kiểm](KIEM-CHUNG-SUA-VI-THE-BOT-1-3.json)), đổi mô tả vai trò của
hàm này. Các lượt cũ, gồm `luot-20261025-r1/r2/r3`, giữ nguyên.
