Đã nối cập nhật vốn vào luồng tới cuối lượt: `Bot1AccountPrefix.mqh`
và `Bot1AccountTickFlow.mqh`, chạy nguyên mã `0x11176..0x16da0`.
`b1-account-tick-flow-20261030-r1` khớp **28/28 ca**; 52 lượt
đánh giá/trả về, 88 lần gọi hàm rút tiền gốc, 94 yêu cầu gửi giả.
So 19.302 lời gọi giao dịch/vốn và 916 lời gọi giờ, cùng bộ nhớ
xuyên suốt. Có số dư/vốn thực, mức vốn cao nhất, vốn đặt tay,
rút tiền/không đủ 60 giây/lỗi chọn lịch sử, lỗi được giữ qua
phần giờ, số 0/âm/NaN và chế độ nến không dấu. Hai cờ được gán
đúng `candle_enabled`, giữ nguyên khung nến. Phần đầu không tự
đổi vốn 0 thành 0,01 hoặc tính khối lượng sớm hơn mã gốc.
Nguồn kiểm `b1-account-tick-flow-check-20261030-r1` và bộ ghép
`b1-all-headers-api-20261030-r7`: **0 lỗi, 0 cảnh báo**.
Trạng thái/khung gọi và phản hồi dịch vụ vẫn được cấp. Còn cổng
đầu/quyền dùng trước `0x11176`, khởi động, đủ nhánh lỗi, ảnh
bảng và phép so hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-account-tick-flow-20261030-r1/comparison.json).

Đã nối chọn giờ vào chặn lỗ ngày, H1, hai đường giao dịch và trả
về: `Bot1TimedTickFlow.mqh`, lượt `b1-timed-tick-flow-20261030-r2`
khớp **15/15 ca**, 50 lượt đánh giá/trả về, 104 yêu cầu gửi giả.
Giữ cùng máy, vùng nhớ và vùng cấp chuỗi từ `0x1128e` đến
`0x16da0`; giờ UTC tại `0x68320` được chuyển đúng sang bộ lọc tin.
So riêng cả dấu vết giờ (419 lời gọi, 10 HTTP giả) và dấu vết
giao dịch (18.267 lời gọi), cùng kết quả tại điểm ghép/cuối lượt.
Có thử lại, dự phòng GMT, dùng cache, mùa hè, chế độ kiểm thử,
hai đường giao dịch và 6 ca chặn lỗ ngày thoát sớm. Nguồn kiểm
`b1-timed-tick-flow-check-20261030-r1` và bộ ghép
`b1-all-headers-api-20261030-r6`: **0 lỗi, 0 cảnh báo**.
R2 dùng lại kết quả MQL5 r1 sau kiểm đúng nguồn/ca/bản dựng/tệp;
kiểm Git bổ sung cả hai kênh kết quả. Trạng thái/khung gọi và
phản hồi dịch vụ vẫn được cấp. Còn vốn/quyền dùng trước `0x1128e`,
khởi động, đầy đủ nhánh lỗi, ảnh bảng và hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-timed-tick-flow-20261030-r2/comparison.json).

Đã phục hồi điều khiển chọn giờ `Bot1BrokerTimeController.mqh`:
`b1-broker-time-controller-20261030-r1` khớp **1.150/1.150 ca**,
37.942 lời gọi. Chạy liên tục mã gốc `0x1128e..0x11bd6`, gồm
nguyên hàm mùa hè Mỹ và hàm lấy giờ qua phản hồi trang; không
đặt lại bộ nhớ giữa các phần. So 9 trường trạng thái trước từng
lời gọi và cuối lượt, chuyển mùa Mỹ/Châu Âu, thử lại 2.000 ms,
lỗi `999`, chế độ kiểm thử và số nguyên sát biên. Giữ đúng
nhân 32 bit cho giờ nhập tay, nhân 64 bit cho giờ tự tìm và
dùng thẳng `TimeGMT()` khi phải dự phòng. Nguồn kiểm
`b1-broker-time-controller-check-20261030-r1` và bộ ghép
`b1-all-headers-api-20261030-r5`: **0 lỗi, 0 cảnh báo**.
Khung gọi/phản hồi dịch vụ được cấp; chưa nối phần vốn/quyền
dùng phía trước hoặc chặn lỗ ngày phía sau, chưa chạy mạng/
hộp thoại thật, chưa kiểm hết lỗi cấp phát/đổi ngày không ghi.
[Kết quả tại máy](bang-chung/kiem-chon-gio/b1-broker-time-controller-20261030-r1/comparison.json).

Đã phục hồi hàm lấy độ lệch giờ từ phản hồi trang giờ chuẩn:
`Bot1BrokerTimeOffset.mqh`, nguyên thân `0x17d20..0x18789`.
Lượt `b1-broker-time-offset-20261030-r5` khớp **685/685 ca**,
7.287 lời gọi: đủ cặp giờ trong ngày, phản hồi lỗi/sai định dạng,
mốc cũ/mới, số nguyên tràn và hai lần đổi ngày giờ không ghi dữ liệu.
Đã sửa giờ ban đầu thành 0 theo lệnh gốc `0x17e90`; nguồn cũ có
thể giữ giờ của lượt trước khi lần đổi đầu thất bại. So cả thông
báo, đối số, mã lỗi và trả về; chuỗi tạm giữ đúng vòng đời.
Nguồn kiểm `b1-broker-time-offset-check-20261030-r4` và bộ ghép
`b1-all-headers-api-20261030-r4`: **0 lỗi, 0 cảnh báo**.
Phản hồi trang/giờ và vùng chuỗi tạm ban đầu được cấp; chưa chạy
HTTP/hộp thoại thật, gây lỗi cấp phát hoặc ghép vào điều phối/EA.
[Kết quả tại máy](bang-chung/kiem-gio-chuan/b1-broker-time-offset-20261030-r5/comparison.json).

Đã nối chặn lỗ trong ngày với kiểm H1, hai đường xử lý và trả về:
`Bot1DailyTickFlow.mqh`, lượt `b1-daily-tick-flow-20261030-r2`
khớp **13/13 ca**, 12.718 lời gọi; 6 ca bị chặn thoát thật mà
không chạy H1/bảng cuối. Các ca tiếp tục có 34 lượt đánh giá/
trả về. So 72 yêu cầu gửi giả, gồm 2 yêu cầu đóng; 4 lần chạy
nguyên thân đóng vị thế/xóa lệnh chờ do vượt ngưỡng. Có ngày
mới, cờ chặn sẵn, ngưỡng bằng/vượt, lịch sử và lỗi chọn lịch sử.
Giữ chung bộ nhớ từ `0x11bd6` tới `0x16da0`. Nguồn kiểm
`b1-daily-tick-flow-check-20261030-r2` và toàn bộ phần nguồn
`b1-all-headers-api-20261030-r3`: **0 lỗi, 0 cảnh báo**.
R2 dùng lại kết quả MQL5 r1 sau kiểm đúng nguồn/ca/bản dựng/tệp;
sửa bộ ghi thông báo phía gốc trước khi đóng. Đối số gọi đầu,
trạng thái và phản hồi dịch vụ được cấp. Còn phần trước gồm
vốn/giờ/quyền dùng, nối khởi động, đủ nhánh lỗi, ảnh bảng và
hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-daily-tick-flow-20261030-r2/comparison.json).

Đã nối kiểm nến H1 trước hai đường xử lý tới bảng/số dư và trả về:
`Bot1HourlyTickFlow.mqh`, lượt `b1-hourly-tick-flow-20261030-r1`
khớp **9/9 ca**, 10.791 lời gọi, 15 lần đọc H1, 29 lượt đánh giá/
trả về, gồm 5 lượt trực tiếp. Quyết định đổi nến dùng lần đọc đầu;
giờ lưu dùng lần đọc thứ hai. Có ca lần hai trở về giờ cũ, tên mã
đổi giữa hai lần đọc, mã rỗng/NULL và vị thế mua/bán. Giữ chung
bộ nhớ từ `0x11ed7` tới `0x16da0`; so 60 yêu cầu gửi giả, 4 lần
sửa và 1 lần đóng. Nguồn kiểm `b1-hourly-tick-flow-check-20261030-r1`
và toàn bộ phần nguồn `b1-all-headers-api-20261030-r2`: **0 lỗi,
0 cảnh báo**. Dữ liệu đầu vào/phản hồi dịch vụ vẫn được cấp;
còn phần trước `0x11ed7`, ghép khởi động, các nhánh lỗi chưa kiểm,
ảnh bảng và hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-hourly-tick-flow-20261030-r1/comparison.json).

Đã nối cả đường vòng chiến lược và đường đánh giá trực tiếp tới
bảng/số dư và trả về: `Bot1TickTradeFlow.mqh`, lượt
`b1-tick-trade-flow-20261030-r3` khớp **9/9 ca**, 11.248 lời gọi,
22 lượt đánh giá/trả về, gồm 6 lượt trực tiếp. Có mã `EURUSD`,
`XauUsd`, rỗng/NULL và vị thế mua/bán trùng mã; so 46 yêu cầu gửi
giả, 4 lần sửa và 1 lần đóng. Giữ cùng bộ nhớ từ `0x11f3f` tới
trả về `0x16da0`; nhánh trực tiếp gọi chỉ số 0, không chuẩn bị lại
chiến lược, và kiểm đủ 8 lần dọn chuỗi/15 thanh ghi khi trả về.
Nguồn kiểm `b1-tick-trade-flow-check-20261030-r1` và toàn bộ phần
nguồn `b1-all-headers-api-20261030-r1`: **0 lỗi, 0 cảnh báo**.
Trạng thái đầu vào và phản hồi dịch vụ vẫn được cấp; còn phần
trước `0x11f3f`, nối khởi động, đủ nhánh lỗi, ảnh bảng và hai EA
hoàn chỉnh. R3 sửa mô tả phạm vi bộ ca, không đổi nguồn MQL5.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-tick-trade-flow-20261030-r3/comparison.json).

Đã nối chọn mã giá và dọn bảng vào luồng thật qua chiến lược,
lịch sử, bảng cuối và trả về: `b1-configured-real-trading-20261029-r6`
khớp **13/13 ca**, 13.681 lời gọi, 23 lượt đánh giá và 48 yêu cầu
gửi giả. Có ba hàng dừng ảo chứa vé còn mở/đã đóng, cờ dọn bật/tắt,
mã `XAUUSD`, `GOLD.a`, `xag`, `gc`; các mã phụ được kiểm khi tắt
chiến lược. Dùng `Bot1RunConfiguredTickFlow` hiện hành, giữ cùng
bộ nhớ từ `0x11f3f` đến trả về `0x16da0`. Không sửa luật giao dịch.
Nguồn kiểm `b1-configured-real-trading-check-20261029-r6` biên dịch
**0 lỗi, 0 cảnh báo**. Còn phần trước `0x11f3f`, đường đánh giá trực
tiếp của mã khác, khởi động và hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-configured-real-trading-20261029-r6/comparison.json).

Đã chạy nguyên hai thân bảng ở cuối vòng thật:
`b1-real-trading-panels-20261029-r2` khớp **10/10 ca**, 23 lượt
đánh giá/lịch sử, 10 lượt bảng mở và 8 lượt bảng lịch sử cuối vòng.
So 12.928 lời gọi, 48 yêu cầu gửi giả; có vị thế mua/bán đang mở,
4 lần sửa và 1 lần đóng. Cả hai phía giữ dữ liệu xuyên suốt rồi
quay về đúng khung gọi; bảng cuối không còn dùng bộ ghi thay thân.
Nguồn kiểm `b1-real-trading-panels-check-20261029-r1`: **0 lỗi, 0 cảnh báo**.
Chưa gồm phần đầu chọn mã/dọn bảng, ảnh bảng thực tế, khởi động,
mọi nhánh lỗi và phép so hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-real-trading-panels-20261029-r2/comparison.json).

Đã nối tiếp vòng thật tới phần cuối cập nhật bảng/số dư và trả về:
`b1-real-trading-tail-20261029-r5` khớp **8/8 ca**, 21 lượt đánh giá,
21 lượt lịch sử, 42 yêu cầu gửi giả và 10.533 lời gọi dịch vụ.
Kiểm cả tắt toàn bộ chiến lược, đổi/không đổi nến M5, bộ đếm tràn,
bật/tắt bảng khi kiểm thử, chỉ số hàng và lỗi ghi ô bảng. Giữ chung
bộ nhớ xuyên suốt `0x12424..0x16da0`; khung quay về được cấp trước
chiến lược đầu tiên, rồi kiểm bản gốc tự khôi phục 11 thanh ghi.
Hai thân bảng ở cuối dùng bộ ghi đủ đối số và thay đổi kiểm tra;
thân bảng trong phần đánh giá vẫn chạy thật. Chưa gồm chọn mã/dọn
bảng phía trước, khởi động, mọi nhánh lỗi và hai EA hoàn chỉnh.
Nguồn kiểm `b1-real-trading-tail-check-20261029-r3`: **0 lỗi, 0 cảnh báo**.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-real-trading-tail-20261029-r5/comparison.json).

Đã nối vòng nhiều chiến lược với thân chuẩn bị, đánh giá và lịch sử
thật: `b1-real-trading-loop-20261029-r10` khớp **10/10 ca**, 51 lượt
đánh giá/trả về, 43 lượt lịch sử và 102 yêu cầu gửi lệnh giả.
Giữ cùng bộ nhớ giữa các chiến lược, so cả bộ lưu lịch sử dùng lại/
tạo lại, bốn kiểu thứ tự mảng và lỗi chọn lịch sử. Bộ kiểm này dùng
chung mẫu vào lệnh chờ; không thay thế các ca quản lý vị thế/lỗi gửi
của phần riêng. Chạy đoạn gốc `0x12424..0x16730`; còn phần đầu chọn
mã/dọn bảng, phần cuối cập nhật bảng/số dư, khởi động và toàn EA.
Nguồn kiểm và 112 tệp `.mqh` đều biên dịch 0 lỗi, 0 cảnh báo.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-real-trading-loop-20261029-r10/comparison.json).
R10 chỉ sửa mô tả phạm vi; dùng lại kết quả MQL5 r9 sau kiểm mã
nguồn, ca thử, bản dựng và tệp kết quả, rồi chạy lại mã gốc.

Đã kiểm thêm tạo lệnh chờ mua/bán: `b1-setup-evaluation-20261029-r13`
khớp **31/31 ca**, gồm 15 yêu cầu tạo lệnh chờ, 42 yêu cầu sửa vị thế
và 8 yêu cầu đóng qua dịch vụ giả. Có ca gửi lỗi/gửi lại và bốn nhánh
thiếu vốn/ký quỹ hoặc lỗi tính ký quỹ; đã sửa đúng bốn thông báo gốc.
Kết quả trả lời gửi được đối chiếu trước khi ghi vào báo cáo. Bản ghi
đọc theo từng phần và được nén ngay khi tạo. Bảy bộ kiểm cũ cùng
112 tệp `.mqh` đều biên dịch 0 lỗi, 0 cảnh báo. Còn vòng nhiều chiến
lược, lịch sử chung và phép so hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-setup-evaluation-20261029-r13/comparison.json).

Đã nối thân thật của phần nạp chiến lược, chuẩn bị và đánh giá giao
dịch trên cùng bộ nhớ: `b1-setup-evaluation-20261029-r9` khớp
**24/24 ca**, đủ 8 chỉ số chiến lược; 41 lần sửa vị thế qua lệnh giả,
16 lần dọn bảng và 23 lần cập nhật kết quả lịch sử. Trả về nơi gọi
giữ đúng ngăn xếp và 15 thanh ghi. Đã sửa ba giá trị bị bỏ sót khi
nối: giờ cuối tuần `0x62414`, cờ quản lý theo giá `0x62490` và ngưỡng
đổi số dư `0x62528`. 112 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo.
Mỗi ca vẫn chỉ chạy một chiến lược; phần tạo lệnh mới đã kiểm thêm
ở đầu trang. Còn ghép vòng nhiều chiến lược, lịch sử dùng chung và toàn EA.
Hai byte quyền dùng giữ nguyên.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-setup-evaluation-20261029-r9/comparison.json).

Đã nối chọn mã giá → 8 cổng chiến lược → bảng và số dư bằng
`Bot1ConfiguredTickFlow.mqh`, dùng chung các mảng và trạng thái.
Lượt `b1-configured-tail-20261029-r8` khớp **375/375 ca**, gồm đủ
256 tổ hợp bật/tắt, 77 trường và 9.736 lời gọi dịch vụ; 1.024 lượt
chiến lược được thay bằng bộ ghi có thay đổi dữ liệu đã định trước.
Đã kiểm bảng nhận dữ liệu vừa đổi, cùng trường hợp không chạy chiến
lược và các bản sao chuẩn bị còn cũ. 112 tệp `.mqh` biên dịch
0 lỗi, 0 cảnh báo. Hai thân bảng mở/đóng vẫn dùng bộ ghi; dọn bảng
ảo tắt trong lượt này. Còn ghép thân chuẩn bị/đánh giá/lịch sử thật,
đường đánh giá riêng và toàn EA.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b1-configured-tail-20261029-r8/comparison.json).

Đã kiểm lại thân đánh giá với hai byte trạng thái gốc giữ nguyên:
**57/57 ca khớp**, 13.606 lời gọi. Bộ kiểm chặn ghi đè cờ và mọi
đường vào hàm quyền dùng; biên dịch 0 lỗi, 0 cảnh báo. Đã kiểm thêm
đoạn trả về thật trong `b1-evaluation-return-20261029-r1`: 57/57 ca,
mỗi ca đủ 8 lần giải phóng chuỗi tạm và khôi phục 15 thanh ghi.
Phần ghép chuẩn bị mới nằm ở đầu trang; cơ chế xác thực vẫn chưa đủ.
[Bằng chứng](../danh-gia-doc-lap/observed-evaluation-bot1-20261029-r1/README.md).

Đã chạy thêm thân lịch sử và sắp xếp thật trong vòng chiến lược:
**27/27 ca khớp**, 208 lần chuẩn bị, 18.942 lời gọi lịch sử; giữ
bộ nhớ qua các chiến lược. Đánh giá giao dịch vẫn là bộ ghi.
Nguồn kiểm biên dịch 0 lỗi, 0 cảnh báo.
[Phạm vi mới](../danh-gia-doc-lap/real-history-loop-bot1-20261029-r1/README.md),
[bộ chuẩn bị 88 ca](../danh-gia-doc-lap/real-setup-loop-bot1-20261029-r1/README.md).

Phần chọn mã giá/dọn bảng nối với 8 cổng đã khớp **856/856 ca**,
nhưng chưa ghép với các thân chạy thật nói trên. Phần sau vòng đã
nối như đầu trang; còn đường đánh giá riêng và toàn EA.
[Bằng chứng phần trước](../danh-gia-doc-lap/tick-dispatch-bot1-20261029-r1/README.md).

Đã phục hồi phần chọn đường theo mã giá trước vòng chiến lược:
**121/121 ca khớp**, gồm các biến thể vàng, bạc và `GC`; giữ đúng
hoa thường, chuỗi, mã lỗi và đường đánh giá trực tiếp. Nguồn/bộ ghép
biên dịch 0 lỗi/cảnh báo. Chưa nối toàn bộ phần xử lý giá mới.
[Phạm vi](../danh-gia-doc-lap/tick-symbol-routing-20261029-r1/README.md).

Đã chạy cả ba thân hàm bảng trong luồng khởi động sau cổng quyền:
**42/42 ca khớp**, 248 giá trị, 2.700 ô bảng/lịch và 57.592 lời gọi.
41 ca bật bảng đều tạo 45 đối tượng; nguồn kiểm biên dịch 0 lỗi/
cảnh báo. Còn ảnh giao diện thật, kiểm quyền và toàn EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-real-panels-20261029-r1/README.md).

Đã chạy hai hàm tìm mức giá và kiểm lệnh gần bằng thân mã thật,
cùng ba hàm lịch trong luồng khởi động: **85/85 ca khớp**, 248 giá trị,
2.700 ô bảng/lịch và 11.127 lời gọi. Biên dịch 0 lỗi/cảnh báo.
Còn ba hàm bảng trong phép kiểm nối, cổng quyền dùng và toàn EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-real-entry-20261028-r1/README.md).

Đã chạy ba thân hàm lịch thật trong luồng khởi động sau cổng quyền
dùng: **158/158 ca khớp**, 248 giá trị, 2.700 ô bảng/lịch và 12.853
lời gọi. Đã kiểm lỗi truyền từ lịch này sang lịch khác; biên dịch
0 lỗi/cảnh báo. Còn cổng quyền dùng, hai hàm tìm mức, ba hàm bảng
trong phép kiểm nối và toàn EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-real-calendars-20261028-r1/README.md).

Đã nối từ phần tin sau cổng quyền dùng đến cuối khởi động:
**239/239 ca khớp**, 248 giá trị, 2.700 ô bảng/lịch và 17.346 lời gọi.
Đã sửa lỗi chép cài đặt vốn quá sớm; 107 tệp ghép biên dịch 0 lỗi/
cảnh báo. Ba thân lấy lịch được cấp kết quả; còn cổng quyền dùng,
thân con trong phép kiểm nối và toàn EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-news-flow-20261028-r1/README.md).

Đã nối vốn/tài khoản → lịch tin dự phòng → ngữ cảnh → chuẩn bị →
cuối khởi động: **93/93 ca khớp**, 247 giá trị và 2.700 ô bảng/lịch.
Đã sửa thứ tự ghi vốn cao nhất; kiểm lại **616/616 ca vốn** vẫn khớp.
106 tệp ghép biên dịch 0 lỗi/cảnh báo. Còn kiểm quyền, khởi tạo lịch
trực tuyến phía trước và toàn EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-account-flow-20261028-r1/README.md).

Đã nối ngữ cảnh → chuẩn bị đầu → cuối khởi động: **459/459 ca khớp**,
238 giá trị, 1.800 ô bảng và 25.100 lời gọi. Giữ chung mã giá, mã
chiến lược và bình luận giao dịch. Bộ ghép 105 tệp biên dịch 0 lỗi/
cảnh báo. Còn phần trước ngữ cảnh và toàn EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-context-flow-20261028-r1/README.md).

Đã nối bước chuẩn bị đầu đến cuối khởi động: **161/161 ca khớp**,
224 giá trị, 1.800 ô bảng và 8.988 lời gọi. Ba ca lỗi mảng/chia 0
dừng đúng, không đi sang phần cuối. Bộ ghép 104 tệp biên dịch 0 lỗi/
cảnh báo. Còn phần trước khởi tạo và toàn EA.
[Phạm vi mới](../danh-gia-doc-lap/startup-preparation-flow-20261028-r1/README.md).

Đã sửa chỗ nối nhầm hai bình luận: **655/655 ca khớp**, 125 giá trị,
1.800 ô bảng và 24.419 lời gọi. Bản cố ý dùng nhầm bình luận bị phát
hiện trong 651 ca; bốn lỗi nối cũ vẫn bị phát hiện. Nguồn kiểm và
103 tệp ghép biên dịch 0 lỗi/cảnh báo. Hai hàm tìm mức và ba hàm bảng
được cấp kết quả; chưa là toàn OnInit/EA.
[Phạm vi hiện hành](../danh-gia-doc-lap/startup-comment-binding-20261028-r1/README.md).

Phần cuối khởi động đã so riêng **309/309 ca**, 74 trường và 1.968
lời gọi; đoạn `0x4e77..0x5658`. Chưa kiểm nhánh lỗi sau `0x5658`.
[Phạm vi phần cuối](../danh-gia-doc-lap/startup-tail-20261028-r1/README.md).

Đã dựng phần trạng thái giao dịch sau chuẩn bị đầu: **315/315 ca**,
54 trường và 1.800 ô bảng khớp mã gốc; đúng mốc nến tuần, đọc số dư
và xóa từng cột theo cờ. Hai hàm tìm mức/dữ liệu MT5 được cấp.
Toàn bộ 101 `.mqh` biên dịch 0 lỗi/cảnh báo. Còn phần cuối OnInit/EA.
[Phạm vi](../danh-gia-doc-lap/startup-trading-state-20261028-r1/README.md).

Đã quan sát bản gốc chạy thật với tám chiến lược tắt và phục hồi 41
đầu vào nội bộ ban đầu. Kiểm đủ 54 trường qua bốn bộ dữ liệu khớp,
giữ 13 trường người dùng cùng mã giá. Toàn bộ 100 `.mqh` biên dịch
0 lỗi/cảnh báo. Đây chưa phải toàn bộ khởi tạo tĩnh hay EA.
[Phạm vi](../danh-gia-doc-lap/startup-inputs-20261028-r1/README.md).

Đã dựng đoạn ngữ cảnh khởi động trước lần chuẩn bị đầu: **298/298 ca**
khớp mã gốc, gồm mã nhận diện gốc, đếm lịch sử, giới hạn lỗ ngày,
kích thước ô và đuôi mã giá. Chưa nối mặc định khi nạp chương trình
và toàn OnInit. Toàn bộ 99 tệp `.mqh` biên dịch 0 lỗi/0 cảnh báo.
[Phạm vi](../danh-gia-doc-lap/startup-context-20261028-r1/README.md).

Đã dựng phần khởi tạo ba lịch tin/chọn mốc chung **637/637 ca** và
nạp lịch dự phòng/hai cờ **108/108 ca**, so với mã gốc. Đã kiểm đủ
900 ô lịch, giữ nguyên đuôi mảng. Toàn bộ 98 tệp `.mqh` biên dịch
0 lỗi, 0 cảnh báo. Chưa có OnInit/EA hoàn chỉnh.
[Phần tin](../danh-gia-doc-lap/news-initialization-20261028-r1/README.md),
[lịch dự phòng](../danh-gia-doc-lap/builtin-news-initialization-20261028-r1/README.md).

Đã nối vòng gọi tám chiến lược; các cổng bật/tắt và thứ tự gọi khớp
**896/896 ca** với bản gốc, trong phép kiểm có thay thân chiến lược
bằng bộ ghi. Chưa có nơi gọi từ sự kiện MT5.
[Phạm vi](../danh-gia-doc-lap/strategy-loop-20261028-r1/README.md).

Đã so thống kê sau từng chiến lược **1.920/1.920 ca** và nối với bước
chuẩn bị/đánh giá trong phép kiểm hai lượt có thay thân bằng bộ ghi.
[Phạm vi](../danh-gia-doc-lap/strategy-cycle-20261028-r1/README.md).

Đã so điều kiện nến H1 trước các chiến lược: **512/512 ca** khớp;
chưa nối bộ điều phối đầy đủ. [Phạm vi](../danh-gia-doc-lap/strategy-hour-20261028-r1/README.md).

Ngày 28/10, cập nhật mới: đã dựng giới hạn lỗ ngày **330/330 ca**
và điều kiện chạy theo giờ/nến **640/640 ca**, mỗi phần đều so với mã
gốc và có hai cách xử lý sai cố ý bị phát hiện. Ghép 90 tệp nguồn
biên dịch 0 lỗi, 0 cảnh báo. Còn điều phối đầy đủ, khởi tạo/sự kiện,
đối ảnh/menu và chạy cặp hai EA hoàn chỉnh; chưa đạt 100%.
[Bằng chứng lỗ ngày](../danh-gia-doc-lap/daily-loss-20261028-r1/README.md),
[bằng chứng giờ/nến](../danh-gia-doc-lap/dispatch-gate-20261028-r1/README.md).

Đã sửa và so **68 giá trị nối**, khớp **432/432 ca** với dữ liệu gốc
sau chuẩn bị. Chưa chạy liên tục toàn bộ phần đánh giá.
[Phạm vi](../danh-gia-doc-lap/preparation-bridge-20261028-r2.md).

Khối vốn/tài khoản khớp **616/616 ca**; [bằng chứng](../danh-gia-doc-lap/initial-state-20261028-r1.md).

Cổng khởi tạo hoạt động/chế độ kiểm thử đã biên dịch sạch; [phạm vi](../danh-gia-doc-lap/initialization-gate-20261028-r1.md).


Ngày 28/10, cập nhật mới: đã dựng toàn bộ hàm lịch sử theo chiến lược
`Bot1StrategyHistory.mqh`, giữ chung bộ lưu qua nhiều lần gọi: **270/270 ca**
và **4/4 nhánh lỗi dãy** khớp. Ghép 88 tệp biên dịch 0 lỗi/0 cảnh báo.
Đã sửa khác biệt phép cộng số không hợp lệ và đo riêng CPU thật; các
phép kiểm cũ có NaN cần rà lại trước kết luận 100%. Còn bộ điều phối
đầy đủ, khởi tạo, các sự kiện và chạy cặp EA.
[Bằng chứng mới](../danh-gia-doc-lap/strategy-history-20261028-r1/README.md).

Ngày 28/10, cập nhật mới: đã dựng toàn hàm tạo bảng trong `Bot1PanelCreation.mqh`,
so bản gốc **170/170 ca khớp**. Bảng dựng thật trên MT5 có
**45 đối tượng, 8 hàng chiến lược**; đã xem ảnh. Ghép 87 tệp
biên dịch 0 lỗi, 0 cảnh báo. Chưa so ảnh bảng với bản gốc; bộ cài đặt
thử có chữ tiêu đề ô bị cắt. Còn khởi tạo đầy đủ, điều phối ngoài,
ảnh menu và chạy cặp hai EA hoàn chỉnh; chưa đạt 100%.
[Bằng chứng tạo bảng](../danh-gia-doc-lap/panel-create-20261028-r1/README.md).

Các đoạn dưới là các mốc cũ, giữ lại để tra bằng chứng.

Ngày 28/10: đã sửa và so hàm dọn khi thoát **62/62 ca**, hàm tạo ô chữ
**172/172 ca**; đủ 72 đầu vào và nạp .set trong MT5 khớp
**288/288 giá trị**. Ghép toàn bộ 86 header biên dịch0lỗi/0cảnh báo.
Còn khởi tạo/điều phối ngoài, toàn bảng/ảnh menu và chạy cặp EA đầy đủ.
Chưa có EA hoàn chỉnh, chưa đạt100%.
[Bằng chứng mới](../danh-gia-doc-lap/panel-cell-20261028-r1/verification.json).

Đã ghép `Bot1EvaluationTradeFlow.mqh`: NFP/lãi suất/CPI → cuối tuần
→ chênh lệch/đặt lại/giới hạn → cổng/nến/mức giá → toàn vòng tạo lệnh.
**175/175ca khớp**, **19.788lần gọi dịch vụ**, các thân con chạy thật.
Nguồn/bộ kiểm0lỗi/0cảnh báo; đã audit riêng cổng dừng/cùng nến/tin nóng.
Lượt ghép dùngvolume0/rúttiềntắt. Còn phần đầu evaluator, khởi tạo,
thống kê/hiển thị/các sự kiệnEA và chạy cặp toàn bot.
[Phạm vi](../danh-gia-doc-lap/continuous-trade-flow-20261027-r1/SPEC.md).

Các mốc dưới đây giữ bằng chứng cũ; phần còn thiếu ghi tại từng mốc
không thay trạng thái hiện tại ở trên.

Đã dựng toàn vòng phát sinh lệnh `Bot1EntryLoop.mqh`: khối lượng →
hạn/xóa quá hạn → cổng vị thế/giá → ký quỹ/kiểm khối lượng → gửi/thử lại.
**168/168ca khớp**, **14.103lần gọi dịch vụ**, các thân con gốc chạy thật.
Nguồn/bộ kiểm0lỗi/0cảnh báo. Lượt ghép dùngchếđộkhốilượng0/rúttiềntắt;
còn nối trước/sau, thống kê/hiển thị/khởi tạo/toànEA.
[Phạm vi](../danh-gia-doc-lap/entry-submission-20261027-r1/SPEC.md).

Đã ghép `Bot1EvaluationEntryLevels.mqh`: tin/cuối tuần/chênh lệch/
đặt lại/giới hạn → cổng vào → lưu thời gian nến và mức giá.
**1.128/1.128ca khớp**, so **22.551 lần gọi dịch vụ** và800ô bảng.
Nguồn trực tiếp/bộ kiểm0lỗi/0cảnh báo. Còn phát sinh lệnh phía sau,
thống kê/hiển thị/khởi tạo và toànEA; chưa chạy cặp toàn bot.
[Phạm vi](../danh-gia-doc-lap/entry-level-cache-20261027-r1/SPEC.md).

Đã ghép `Bot1EvaluationNewsAndOrders.mqh`: tin → cuối tuần →
lưu/hủy/đặt lại lệnh → kiểm soát số lệnh chờ. **989/989ca khớp**,
so **20.220 lần gọi dịch vụ**,500ô bảng và trạng thái trước mỗi dịch vụ.
Nguồn trực tiếp/bộ kiểm0lỗi/0cảnh báo. Còn cổng vào/cập nhật mức giá/
phát sinh lệnh phía sau, khởi tạo/hiển thị/toànEA.
[Phạm vi](../danh-gia-doc-lap/news-orders-20261027-r1/SPEC.md).

Đã ghép `Bot1NewsFridaySpreadRestoreFlow.mqh`: tin → cuối tuần →
lưu/hủy khi chênh lệch cao → đặt lại lệnh khi chênh lệch thấp.
**801/801ca khớp**, so **19.260 lần gọi dịch vụ**, gồm mở/gửi/thử lại/
báo lỗi và500ô bảng. Nguồn/bộ kiểm0lỗi/0cảnh báo. Còn giới hạn và
điều kiện vào lệnh phía sau, khởi tạo/hiển thị/toànEA.
[Phạm vi](../danh-gia-doc-lap/spread-restore-20261027-r1/SPEC.md).

Đã ghép `Bot1NewsFridaySpreadFlow.mqh`: tin → đóng cuối tuần →
lưu/hủy khi chênh lệch cao. **640/640 ca khớp**, so **18.434 lần gọi dịch
vụ** và 500 ô bảng; nguồn/bộ kiểm 0 lỗi/0 cảnh báo. Còn đặt lại lệnh
khi chênh lệch thấp, giới hạn và điều kiện vào lệnh; chưa là toànEA.
[Phạm vi](../danh-gia-doc-lap/high-spread-20261027-r1/SPEC.md).

Đã ghép `Bot1NewsFridayFlow.mqh`: tin → đóng cuối tuần, giữ chung
trạng thái và toàn thân đóng/hủy/gửi. **406/406 ca khớp**, so **15.361 lần
gọi dịch vụ**; nguồn trực tiếp/bộ kiểm 0 lỗi/0 cảnh báo. Chưa là toànEA;
còn nhánh chênh lệch giá/giới hạn và điều kiện vào lệnh phía sau.
[Phạm vi](../danh-gia-doc-lap/news-friday-20261027-r1/SPEC.md).

Đã ghép `Bot1NewsFilterPipeline.mqh`: NFP → lãi suất → CPI → chọn lịch,
chung trạng thái và hủy/đóng/gửi. **133/133 tình huống khớp**,
so **10.243 lần gọi dịch vụ** và trạng thái trước mỗi lần/cuối đoạn.
Nguồn trực tiếp/bộ kiểm biên dịch 0 lỗi/0 cảnh báo. Chỉ phần tin;
chưa là EA đầy đủ. [Phạm vi](../danh-gia-doc-lap/news-pipeline-20261027-r1/SPEC.md).

Đã dựng `Bot1ReleaseCalendars.mqh` lấy lịch lãi suất/CPI theo đúng
điều kiện gốc: **490/490ca thường +16/16ca lỗi mảng khớp** mỗi bot,
đủ mảng xuôi/ngược, mã dự phòng, lỗi5401và thông báo. Hai bản biên dịch0/0.
Còn ghép người gọi IR/CPI vào luồng tin; NFPđã có nguồn ghép riêng.
[Phạm vi](../danh-gia-doc-lap/remaining-news-calendars-20261027-r1/SPEC.md).

Đã ghép nguyên nhánh NFP trong `Bot1NfpFilter.mqh`: lịch kinh tế,
lịch dự phòng, kiểm giờ, hủy lệnh chờ và đóng vị thế qua gửi yêu cầu.
**107/107tình huống khớp**, so3.723lần gọi dịch vụ và trạng thái trước
mỗi lần/cuối nhánh; đã đi qua42lần gửi và17lần thân đóng vị thế.
Mã/bộ kiểm trực tiếp biên dịch0lỗi/0cảnh báo. Dữ liệu dịch vụ được cấp;
chưa là toànEA. [Phạm vi ghép](../danh-gia-doc-lap/nfp-filter-20261027-r1/SPEC.md).

Đã dựng `Bot1NewsSelector.mqh` chọn thời điểm và nhãn tin theo đúng
thứ tự đọc giờ máy chủ: **961/961ca khớp**, gồm946ca kiểm lại hàm số
cũ sau sửa phép nhân phút32bit. Đã so nhãn rỗng/NFP/Interest rates/CPI,
trạng thái đổi giữa lần đọc và tràn số. Nguồn trực tiếp/bộ kiểm0/0.
Nhánh NFP dự phòng đã có bằng chứng thêm về chuỗi ngày; chưa ghép hết.
[Phạm vi](../danh-gia-doc-lap/news-selector-20261027-r1/SPEC.md).

Đã dựng `Bot1PendingDistanceCancel.mqh` cho hai chiều hủy lệnh chờ
khi đủ khoảng cách: **698/698 ca khớp** (349ca mỗi chiều), chạy nguyên
thân hủy/gửi. Có ca thay giá/khoảng cách/vé giữa lần đọc; giữ giá tham
chiếu trước đọc giá lệnh và khoảng cách mới sau đó. Hai bản biên dịch0/0.
Còn nối điều kiện giờ tin/đóng vị thế trong evaluator.
[Phạm vi](../danh-gia-doc-lap/pending-distance-20261027-r1/SPEC.md).

Đã dựng `Bot1NfpCalendar.mqh` tìm lịch NFP thật theo hàm gốc:
**1.916/1.916 ca thường +8/8 ca mảng thiếu khớp**; có cả mảng đọc
xuôi/ngược, mã dự phòng, thứ tự dịch vụ và mã lỗi cuối. Nguồn trực tiếp
và bộ kiểm biên dịch0/0. Dữ liệu lịch được cấp; còn nối nhánh hủy/đóng
và lịch trực tuyến. [Phạm vi](../danh-gia-doc-lap/nfp-calendar-20261027-r1/SPEC.md).

Đã ghép `Bot1EvaluationResizeFlow.mqh`: cổng vốn → toàn bước tính
khối lượng/rút tiền/đổi tiền → tạo lại lệnh chờ qua xóa/mở/gửi thật.
**316/316 ca thường +2/2 ca chia0 khớp**; giữ chung chỉ số/mảng,
không đặt lại trạng thái giữa các phần. Bản nguồn trực tiếp và bộ kiểm
đều biên dịch0lỗi/0cảnh báo. Còn nối phía trước/sau và toànEA.
[Phạm vi](../danh-gia-doc-lap/resize-flow-20261027-r1/SPEC.md).

Đã phục hồi thêm toàn bước tính khối lượng `Bot1VolumeRuntime.mqh`:
**1003/1003 ca thường** khớp từng byte, **5/5 ca chia 0** dừng đúng,
so cả đọc lại dữ liệu, thứ tự/chuỗi thông báo, ghi vốn và toàn mảng khối lượng.
Nguồn gọi MT5 trực tiếp và bộ kiểm đều biên dịch 0 lỗi/0 cảnh báo.
Còn nối vào toàn bộ hàm đánh giá/EA; trạng thái ngay điểm lỗi sau
lần đọc dịch vụ cuối chưa được xuất đủ. [Phạm vi](../danh-gia-doc-lap/volume-runtime-20261027-r1/SPEC.md).

# bot-cua-toi-1

Đã dựng cổng thay đổi vốn trước bước tính khối lượng/tạo lại lệnh:
**973/973 ca thường,6/6 ca chia0 khớp**, biên dịch0lỗi/0cảnh báo.
Giữ đúng ghi mốc vốn trước lời gọi kế của bot1. Chưa nối bước tính
khối lượng với cổng này hoặc toànEA.
[Phạm vi](../danh-gia-doc-lap/resize-balance-gate-20261027-r1/README.md).

Đã viết vòng tạo lại lệnh chờ sau thay đổi khối lượng: **278/278 ca
khớp**, đủ200ô bảng,35trường/4chuỗi và dịch vụ/thông báo/chờ. Chạy
nguyên các thân xóa/mở/gửi của bot1 riêng; đầu vào sau tính khối lượng
và dịch vụ được cấp. Biên dịch0lỗi/0cảnh báo; còn cổng trước vòng và EA.
[Phạm vi và bằng chứng](phan-tich/chuong-trinh-chinh/pending-resize-20261027-r1/README.md).

Đã chốt cờ nhánh vé đầu0 ở cạnh quản lý khi đổi nến:
**3.628/3.628 ca khớp**, biên dịch0lỗi/0cảnh báo. Chạy liên tục từ
đầu đánh giá tới đúng nhánh trong thân quản lý thật, giữ nguyên cờ
bản quyền. Ngày/phiên/tổng vị thế/ngăn xếp và byte vào được cấp;
chưa nối mọi đường hàm điều phối hoặc toàn bộ vòng quản lý.
[Công thức, nguồn và giới hạn](phan-tich/chuong-trinh-chinh/first-zero-caller-20261027-r1/README.md).

Đã nối đầu đánh giá qua vòng bổ sung dừng lỗ/chốt lời, thân sửa vị thế và
thân gửi: **1.172/1.172 ca khớp**, bốn thời điểm chụp đủ trường yêu cầu/
kết quả và chuỗi; biên dịch **0 lỗi/0 cảnh báo**. Thân hàm con chạy thật,
dịch vụ được cấp; chưa nối phần quản lý tiếp theo hoặc toàn EA.
[Phạm vi và bằng chứng](../danh-gia-doc-lap/evaluation-stops-20261027-r1/README.md).

Đã viết phần đầu đánh giá qua giờ giao dịch, thông báo và cập nhật giá/
lịch hiện tại: **1.594/1.594 ca khớp**, gồm 30 giá trị và toàn bộ dịch vụ,
đối số, chuỗi UTF-16/NULL theo thứ tự. Hai bản dựng đều **0 lỗi/0 cảnh báo**.
Đối chứng chạy nguyên mã bot 1, không lấy kết quả bot 3 làm mẫu. Dịch vụ
được cấp; còn phần quét lệnh/vị thế, ngữ cảnh nối tiếp và toàn bộ EA.
[Nguồn, bằng chứng và giới hạn](phan-tich/chuong-trinh-chinh/evaluation-prelude-complete-20261027-r1/README.md).

Đã ghép nạp cấu hình → ghi chú/mã/đổi tiền → chuẩn bị: **432/432 ca khớp**,
so **127 giá trị và toàn bộ ghi chú lệnh**. Ba thân gốc chạy liên tục,
kiểm cả chỉ số và chỗ quay về của lời gọi chuẩn bị; không đặt lại ở giữa.
Biên dịch 0 lỗi/0 cảnh báo. Chưa nối bước này với đánh giá trong EA đầy đủ.
[Đặc tả và giới hạn](../danh-gia-doc-lap/strategy-setup-20261027-r1/SPEC.md).

Đã thêm phần ghi chú, mã nhận diện và đổi tiền trước khi chuẩn bị:
**760/760 ca khớp**, gồm chuỗi đầy đủ và thứ tự đọc thông tin; thêm
**2/2 ca** chia 0 dừng đúng loại lỗi. Biên dịch 0 lỗi/0 cảnh báo.
Đây là đoạn đã so riêng, chưa ghép toàn bộ chương trình chính.
[Nguồn, bằng chứng và giới hạn](phan-tich/chuong-trinh-chinh/strategy-context-20261027-r1/SPEC.md).

Đã nối nạp cấu hình với chuẩn bị dữ liệu: **432/432 ca khớp**, so 119 giá
trị và đối số chỉ báo. Đã bổ sung đủ sáu ô phụ còn thiếu để truyền sang bước
chuẩn bị; tên mã/comment/vốn vẫn được cấp, chưa nối EA chính.
[Bằng chứng và giới hạn](phan-tich/chuong-trinh-chinh/profile-preparation-20261027-r1/README.md).

Đã thêm đoạn sau khi có giá cơ sở đến đặt lệnh chờ: **416/416 ca khớp**
giữa mã gốc và MQL5, biên dịch **0 lỗi/0 cảnh báo**. Đoạn này vẫn nhận giá
và dịch vụ từ phần trước, chưa phải EA đầy đủ.
[Bằng chứng](phan-tich/chuong-trinh-chinh/pending-submission-20261026-r1/README.md).

Đã dựng thân chuẩn bị tại `0x7500..0x831d`: **1.060/1.060 ca khớp** 87 giá
trị và thứ tự gọi, gồm lỗi chỉ báo/lấy giá, NaN và vô cực. Thêm **12/12 ca**
khớp loại lỗi dừng vì chia 0 hoặc thiếu phần tử; chưa so đủ trạng thái trước
lỗi. Biên dịch 0 lỗi/cảnh báo; còn nối EA và kiểm toàn bộ.
[Nguồn, bằng chứng và giới hạn](phan-tich/chuong-trinh-chinh/preparation-complete-20261026-r1/SPEC-r2.md).

Đã viết khối nạp 8 cấu hình và điều chỉnh khoảng giá: **432/432 ca native/MQL5
khớp từng bit**, gồm hai chế độ HL, hạt giống 32-bit, số NaN/vô cực và bốn ô
điều chỉnh; biên dịch **0 lỗi, 0 cảnh báo**. [Đặc tả và phép kiểm](phan-tich/chuong-trinh-chinh/profile-parameters-20261026-r1/README.md).
Lượt 27/10 đã kiểm lại tiền nạp và đủ 127 byte của 22 trường ở mọi cấu hình;
bộ dò dừng ngay nếu còn thanh ghi chưa xác định. Kết quả mới vẫn 432/432,
mã kiểm `6dc91e38...`; chưa nối phần nạp này vào EA.

Vòng quản lý mua/bán đã ghép cùng các hàm bảng/sửa/đóng/gửi và khớp
**352/352 ca**, biên dịch **0 lỗi/0 cảnh báo**. Dữ liệu và kết quả gửi
của MT5 được cấp trong bộ kiểm; **chưa có EA đầy đủ**.
[Phạm vi mới](../PHAN-TICH-GHEP-QUAN-LY-BOT-1.md).

Mới kiểm dừng lỗ thật theo thời gian mua/bán: **492/492 ca khớp**,
biên dịch **0 lỗi, 0 cảnh báo**. Hàm sửa và khối báo lỗi được cấp trả lời;
chưa phải toàn quản lý hoặc EA.
[Phạm vi mới](../PHAN-TICH-NHANH-THAT-BOT-1-3.md).

Mới thêm phần cuối quản lý mức ảo: **1.260/1.260 ca khớp**, gồm cờ có sẵn,
bộ đếm và đủ 1.500 ô bảng với vé ở đầu/giữa/cuối, trùng hoặc không khớp.
Biên dịch **0 lỗi, 0 cảnh báo**. Hàm đóng được chặn ở ranh giới;
chưa phải toàn quản lý hoặc EA. [Phạm vi](../PHAN-TICH-KET-THUC-AO-BOT-1-3.md).

Đã viết bốn hàm bảng dừng ảo: 220/220 ca khớp mã gốc/MQL5/máy đo
quá khứ, thêm hai ca lỗi mảng chạy thật khớp trạng thái trước lỗi.
Biên dịch 0 lỗi/cảnh báo, gồm bản dùng API MT5 thật chỉ biên dịch.
Còn nhánh lỗi chưa chạy, dòng/cột báo lỗi khác, khởi động lại và
ghép quản lý vị thế/toàn EA;
[phạm vi và bước còn thiếu](../PHAN-TICH-BANG-DUNG-AO-BOT-1-3.md).

Đã dựng hàm sửa dừng lỗ/chốt lời vị thế theo vé `0x26d20`: kiểm
chương trình dừng, chọn vé, tạo yêu cầu sửa rồi gửi/thông báo.
1.596/1.596 ca khớp mã gốc/MQL5/máy đo quá khứ (83 ca dừng, 33 ca chọn
vé thất bại, 1.480 ca gửi), chạy đủ 196/196 lệnh máy; biên dịch 0 lỗi/
cảnh báo. Truy vấn/kết quả gửi được cấp. Còn 19 nơi gọi và giá trị
truyền vào, tài khoản/mã lỗi thật, cài đặt, hiển thị, khởi động lại,
lỗi cấp bộ nhớ và toàn EA; [phạm vi](../PHAN-TICH-SUA-VI-THE-BOT-1-3.md).

Đã ghép quét/chọn vị thế mua/bán qua toàn bộ phần đóng/gửi/thông báo:
lượt r3 khớp 4.600/4.600 ca mã gốc/MQL5/máy đo quá khứ (2.300 ca mỗi
chiều), gồm số 32/64 bit, chuỗi trống, trạng thái tại các lần đọc dữ
liệu và hai ca đổi dữ liệu sau lần kiểm đóng đầu. Biên dịch 0 lỗi/cảnh
báo. Còn nơi gọi, trạng thái tài khoản/mã lỗi thật, cài đặt, hiển thị,
khởi động lại, lỗi cấp bộ nhớ và toàn EA;
[phạm vi](../PHAN-TICH-CHON-VI-THE-DONG-BOT-1-3.md).

Đã dựng hai hàm kiểm điều kiện/đóng vị thế qua chọn cách khớp, gửi
và thông báo: 2.589/2.589 ca khớp mã gốc/MQL5/máy đo quá khứ, gồm
trạng thái và thứ tự đọc dữ liệu. Biên dịch 0 lỗi/cảnh báo. Còn nguồn
giá trị dùng chung, nơi gọi và toàn EA; [phạm vi](../PHAN-TICH-DONG-VI-THE-BOT-1-3.md).

Đã ghép chọn lệnh mua/bán cần hủy → hủy/gửi → dọn bảng → thông báo:
2.522/2.522 ca khớp mã gốc/MQL5/máy đo quá khứ; biên dịch 0 lỗi/cảnh
báo. Chưa ghép toàn EA hoặc kiểm tài khoản thực. [Phạm vi](../PHAN-TICH-HUY-LENH-CHO-BOT-1-3.md).

Đã dựng hủy một lệnh chờ: 964/964 ca khớp mã gốc, chương trình MQL5
và máy đo quá khứ; biên dịch 0 lỗi/cảnh báo. Phép ghép chọn lệnh mới
được nêu phía trên; còn toàn EA. [Bằng chứng](../PHAN-TICH-HUY-LENH-CHO-BOT-1-3.md).

Đã dựng hai hàm đếm lệnh và dọn bảng 100 hàng: 307/307 ca khớp cả
chương trình MQL5 và máy đo quá khứ; biên dịch 0 lỗi/cảnh báo.
[Phạm vi và phần còn thiếu](../PHAN-TICH-QUET-LENH-BOT-1-3.md).

Đã so chung hàng đợi → tạo yêu cầu → kiểm cách khớp → gửi → thông báo:
818/818 ca khớp trong chương trình MQL5 và máy đo quá khứ. Biên dịch
0 lỗi/cảnh báo. Thuộc tính/kết quả gửi/lỗi được cấp trong bộ kiểm;
chưa có EA đầy đủ. [Bằng chứng](../PHAN-TICH-CHUOI-DAT-LENH-BOT-1-3.md).

Đã dựng hàng đợi/thử lại: 374 ca khớp trong script và máy đo quá khứ;
nội dung mã lỗi: 5.826 ca khớp. Biên dịch 0 lỗi/cảnh báo.
[Phạm vi](../PHAN-TICH-HANG-DOI-BOT-1-3.md). Phép so chung mới được
nêu phía trên; chưa có EA đầy đủ.

Đã dựng hàm gửi/thông báo: 1.201 ca khớp; ghép với tạo yêu cầu:
1.687 ca khớp. Biên dịch 0 lỗi/cảnh báo. Kết quả gửi được cấp trong
bộ kiểm; phép so riêng này chưa ghép hàng đợi. Phép ghép mới đã nêu
phía trên; nơi giao dịch thật và toàn EA vẫn chưa kiểm.
[Bằng chứng](../PHAN-TICH-GUI-LENH-BOT-1-3.md).

Đã dựng chọn cách khớp lệnh: 3.096 ca khớp; chuẩn bị yêu cầu lệnh chờ:
1.607 ca và 16 ca bổ sung khớp. Chưa gửi lệnh trong phần này.
[Bằng chứng](../PHAN-TICH-TAO-YEU-CAU-CHO-BOT-1-3.md).

Đã dựng giờ theo mùa: 4.737/4.737 ca khớp kết quả và thứ tự gọi;
biên dịch 0 lỗi/cảnh báo. [Giới hạn](../PHAN-TICH-GIO-MUA-HE-BOT-1-3.md).
Chưa có EA chính hoàn chỉnh.

Đã dựng kiểm khối lượng hợp lệ: 1.834/1.834 ca khớp, gồm 27 ca dừng vì
chia 0 chạy thật trong MT5 riêng. [Phạm vi](../PHAN-TICH-KHOI-LUONG-HOP-LE-BOT-1-3.md).

Luồng mới bắt buộc: [phân tích toàn bộ trước khi viết tiếp](../BAN-DO-TOAN-BO-BOT-1-3.md).
Bản đồ có đủ 84 hàm trong bản chụp. Đã nối 72 dòng cài đặt với vị trí
lưu và mặc định: 648/648 lần đối chiếu khớp. Đã đọc trực tiếp nhãn nhìn
thấy và ba menu/11 lựa chọn. Còn kiểu/phạm vi, tác dụng đầy đủ và tài nguyên.
[Bảng cài đặt](../PHAN-TICH-CAI-DAT-BOT-1-3.md).

Đã dựng phần nạp vốn/tên lưu/mốc thời gian, 616/616 ca khớp mã gốc;
biên dịch 0 lỗi, 0 cảnh báo. [Menu và khởi động](../PHAN-TICH-MENU-VA-KHOI-TAO-BOT-1-3.md).

Đã kiểm đủ 256 cách bật/tắt tám chiến lược, 2.048 lần kiểm nhánh gốc
đều khớp. Nguồn `Bot1StrategySelection.mqh` khớp lại 256/256 ca;
[báo cáo nguồn mới](../PHAN-TICH-CHON-CHIEN-LUOC-MQL5-BOT-1-3.md).
[Kết quả mã gốc](../PHAN-TICH-BAT-TAT-BOT-1.md).

Phần vốn vừa ghép khớp 1.700/1.700 ca; kiểm ký quỹ khớp 1.141/1.141 ca.
[Bằng chứng](../PHAN-TICH-LUONG-VON-VA-KY-QUY-BOT-1-3.md).

Chưa có EA MQL5 hoàn chỉnh. Đã xuất 84 hàm từ bảng mã mới và dựng lại
hai hàm mức giá; 1.104/1.104 ca so với đoạn mã gốc trùng kết quả.

Lượt tiếp đã thêm xác nhận mức giá, lọc lệnh chờ gần và bảng tham số gốc
của 8 chiến lược: 1.096/1.096 ca mới và 48/48 giá trị khớp.
Xem [kết quả phần mới](../PHAN-TICH-VAO-LENH-BOT-1-3.md).

Lượt mới nhất thêm tính khoảng cách/thời hạn và bảng cơ bản của từng
chiến lược: 1.050/1.050 ca, 16/16 bảng khớp; biên dịch 0 lỗi, 0 cảnh báo.
Xem [phạm vi và nguồn mới](../PHAN-TICH-DIEU-CHINH-BOT-1-3.md).

Đã ghép thêm đổi tiền tệ với tính khối lượng: 783/783 ca khớp; phần đổi
tiền riêng khớp 1.530/1.530 ca. [Bằng chứng và giới hạn](../PHAN-TICH-KHOI-LUONG-BOT-1-3.md).

Đã dựng cập nhật vốn sau khi rút tiền: 915/915 ca khớp; ghi/đọc qua hai
lần mở MT5 riêng đạt. [Kết quả mới](../PHAN-TICH-RUT-TIEN-BOT-1-3.md).

- [Phân tích và giới hạn](../PHAN-TICH-BOT-1-3.md)
- [Nguồn mức giá](source/MQL5/Include/bot-cua-toi-1/Bot1PriceLevels.mqh)
- [Bộ kiểm MQL5](source/MQL5/Scripts/bot-cua-toi-1/Bot1PriceLevelsCheck.mq5)
- [Mã C trung gian hiện hành](phan-tich/luot-20261023-data-v2/ma-trung-gian.c)
- [Danh sách hàm](phan-tich/luot-20261023-data-v2/danh-sach-ham.json)
- [Kết quả kiểm](bang-chung/kiem-muc-gia/gia-20261023-r1/comparison.json)

Thư mục `phan-tich/ban-ex5-05/` là bằng chứng cũ, được giữ nguyên.

Đã dựng hàm sắp xếp hai mảng lịch sử `Bot1HistorySort.mqh` tại `0x47950`.
Lượt `history-sort-20261025-r1` khớp 512/512 ca thường với mã gốc,
biên dịch 0 lỗi/0 cảnh báo. Ca lỗi, nơi gọi, phần tổng hợp lịch sử,
khởi động lại và toàn EA chưa kiểm.

Các đoạn đầu của quản lý vị thế cũng đã được kiểm riêng:
340 ca đọc/lọc và đóng theo nến, 266 ca bảng 100 vé/giá mở, 924 ca
nhánh bắt đầu dừng ảo; cả ba lượt khớp mã gốc/MQL5, biên dịch 0 lỗi/
0 cảnh báo. Đây chưa phải hai hàm quản lý đầy đủ; các nhánh dời dừng
còn lại, nơi gọi, điều phối và toàn EA vẫn mở.

Trong 924 ca dừng ảo có 364 ca đầu nhánh, 156 ca theo thời gian,
220 ca theo khoảng cách và 184 ca kiểm trượt giá. Các ca này dùng
dịch vụ con giả lập ở ranh giới lời gọi; chưa chứng minh giao dịch thật.

Đã sửa ba nơi gọi đóng sang hàm kiểm điều kiện như gốc. Kiểm lại nguồn
hiện hành: 340/340, 266/266 và 924/924 ca khớp; thêm 36/36 ca chạy
hàm kiểm đóng thật từ ba nơi gọi, luôn chặn trước gửi lệnh.
[Bằng chứng và giới hạn](../PHAN-TICH-GHEP-KIEM-DONG-QUAN-LY-BOT-1.md).
