Đã phục hồi hàm lấy độ lệch giờ từ phản hồi trang giờ chuẩn:
`Bot3BrokerTimeOffset.mqh`, nguyên thân `0x20150..0x20bb9`.
Lượt `b3-broker-time-offset-20261030-r3` khớp **685/685 ca**,
7.287 lời gọi: đủ cặp giờ trong ngày, phản hồi lỗi/sai định dạng,
mốc cũ/mới, số nguyên tràn và hai lần đổi ngày giờ không ghi dữ liệu.
Giờ ban đầu được đặt 0 đúng lệnh gốc `0x202c0`; tránh giữ giờ của
lượt trước khi lần đổi đầu thất bại. So cả thông báo, đối số,
mã lỗi, chuỗi tạm và trả về. Nguồn kiểm
`b3-broker-time-offset-check-20261030-r3` và bộ ghép
`b3-all-headers-api-20261030-r7`: **0 lỗi, 0 cảnh báo**.
Phản hồi trang/giờ và vùng chuỗi tạm ban đầu được cấp; chưa chạy
HTTP/hộp thoại thật, gây lỗi cấp phát hoặc ghép vào điều phối/EA.
[Kết quả tại máy](bang-chung/kiem-gio-chuan/b3-broker-time-offset-20261030-r3/comparison.json).

Đã nối chặn lỗ ngày với H1, hai đường xử lý và trả về:
`Bot3DailyTickFlow.mqh`, lượt `b3-daily-tick-flow-20261030-r4`
khớp **13/13 ca**, 43.774 lời gọi; 6 ca bị chặn thoát thật mà
không chạy tiếp H1/bảng cuối. Các ca tiếp tục có 38 lượt đánh
giá/trả về. Có 4 lần chạy phần đóng/xóa do vượt ngưỡng, 248
lượt gửi giả và 2 lượt đóng. So ngày mới, cờ chặn sẵn, ngưỡng
bằng/vượt, lịch sử và lỗi chọn lịch sử. Giữ cùng bộ nhớ từ
`0x19084` đến `0x1fb77`; đoạn đóng/xóa chèn thẳng
`0x1938c..0x19a1c` chạy nguyên mã, không thay bằng hàm ghi nhận.
Nguồn kiểm `b3-daily-tick-flow-check-20261030-r2` và toàn bộ phần
nguồn `b3-all-headers-api-20261030-r6`: **0 lỗi, 0 cảnh báo**.
Trạng thái/khung gọi và phản hồi dịch vụ vẫn được cấp; còn phần
đầu vốn/giờ/quyền dùng, khởi động, đủ nhánh lỗi, ảnh bảng và hai
EA hoàn chỉnh. Bản nháp chỉ kiểm biên dịch được giữ riêng trong
`tested-sources`; kết quả chấp nhận là phép so mã gốc/MQL5 r4.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-daily-tick-flow-20261030-r4/comparison.json).

Đã nối bước kiểm nến H1 trước chọn mã vào cả hai đường xử lý:
`b3-hourly-tick-flow-20261030-r3` khớp **7/7 ca**, 36.287 lời gọi,
30 lượt đánh giá và 186 lần gửi giả. Giữ đúng giá trị nến cũ và
lần đọc đầu để quyết định có cập nhật thống kê; khi nến đổi, giá
trị lưu lấy từ lần đọc thứ hai. Có ca hai lần đọc khác nhau và
đổi mã đang xử lý giữa hai lần đọc; bước chọn mã vẫn chạy sau đó.
`Bot3HourlyTickFlow.mqh` nối nguyên đoạn `0x194ef..0x1fb77`.
Nguồn kiểm và bộ ghép toàn tệp `.mqh` biên dịch **0 lỗi, 0 cảnh báo**.
Còn phần trước `0x194ef`, ghép trạng thái khởi động, đủ nhánh lỗi,
ảnh bảng và phép so hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-hourly-tick-flow-20261030-r3/comparison.json).

Đã nối cả hai đường chọn mã: vòng chiến lược và đánh giá trực tiếp,
cùng đi tới bảng/số dư và trả về. `b3-tick-trade-flow-20261030-r4`
khớp **10/10 ca**, 30.305 lời gọi; 25 lượt đánh giá gồm 7 lượt trực
tiếp, 136 lần gửi giả, 4 lần sửa và 1 lần đóng. Có mã không nhận
diện, mã viết khác hoa/thường, chuỗi rỗng/NULL và vị thế cùng mã.
`Bot3RunTickTradeFlow` gọi trực tiếp với chỉ số/cờ `0,0` như
`0x19d03`; nhánh này không chạy chuẩn bị, quét hiện diện hoặc cập
nhật thống kê từng chiến lược. Giá trị trả về chỉ cho biết đường
đã chọn: `true` là vòng chiến lược, `false` là đánh giá trực tiếp.
Đã đồng bộ bản sao mã dự phòng với mã biểu đồ; bộ kiểm cũng cấp
cùng mã biểu đồ cho hai phía, kể cả NULL.
Nguồn kiểm và bộ ghép toàn tệp `.mqh` đều **0 lỗi, 0 cảnh báo**.
Trạng thái chuẩn bị ban đầu còn được cấp trong bộ kiểm; chưa nối
khởi động, phần trước `0x19550`, đủ nhánh lỗi hoặc so hai EA đầy đủ.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-tick-trade-flow-20261030-r4/comparison.json).

Đã nối chọn mã giá → dọn bảng dừng/chốt lời ảo → vòng chiến lược
→ lịch sử/bảng/số dư → trả về: `b3-configured-real-trading-20261030-r2`
khớp **22/22 ca**, 37.596 lời gọi, 24 lượt đánh giá và 162 lần gửi giả.
Dùng `Bot3ConfiguredTickFlow.mqh`, giữ cùng bộ nhớ từ `0x19550`
đến `0x1fb77`. Có 11 mẫu mã cố định, cờ dọn bảng bật/tắt, bảng chứa
vé còn mở/đã đóng và các vị thế mua/bán; các mã phụ được thử khi
tắt chiến lược.

Đã phát hiện thêm chuỗi mã nội bộ tại `0x6d200`: bản gốc tìm chuỗi
này sau `xau`, trước `XAG`. Nguồn giữ đúng bước này và mã lỗi khi
chuỗi rỗng hoặc NULL; chưa gán tên cài đặt người dùng cho trường
nội bộ chưa rõ nguồn này. Có ca `EURUSD` được nhận nhờ chuỗi `EUR`.
Nguồn kiểm `b3-configured-real-trading-check-20261030-r2` và bộ ghép
118 tệp `.mqh` đều **0 lỗi, 0 cảnh báo**. Còn phần đầu trước
`0x19550`, nhánh đánh giá trực tiếp khi mã không được nhận diện,
nối khởi động và phép so hai EA đầy đủ.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-configured-real-trading-20261030-r2/comparison.json).

Đã nối vòng thật tới bảng và số dư cuối lượt, trả về tại `0x1fb77`:
`b3-real-trading-tail-20261030-r2` khớp **9/9 ca**, 32.659 lời gọi,
24 lượt đánh giá, 162 lần gửi giả, 6 lần sửa và 2 lần đóng.
`Bot3DispatchTail.mqh` giữ đúng 9 hàng, đọc nến M5 hai lần khi đổi,
làm mới số dư mỗi hai lượt và cách tràn bộ đếm như bản gốc.
Có ca tắt bảng, chế độ kiểm thử, hàng đầu 255, lỗi ghi ô và vị thế
mua/bán còn mở. Hai thân bảng chạy thật; dữ liệu không đặt lại ở
điểm nối. Kiểm trả về và khôi phục đủ 15 thanh ghi của hàm ngoài.
Nguồn kiểm và bộ ghép toàn tệp `.mqh` đều **0 lỗi, 0 cảnh báo**.
Còn phần đầu điều phối trước `0x1a68e`, nối khởi động, ảnh bảng,
đủ nhánh lỗi và phép so hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-real-trading-tail-20261030-r2/comparison.json).

Đã ghép vòng 9 chiến lược với thân chuẩn bị, đánh giá và lịch sử
thật: `b3-real-trading-loop-20261030-r2` khớp **14/14 ca**,
72.514 lời gọi, 53 lượt đánh giá/trả về, 44 lượt lịch sử, 26 lượt
sắp xếp và 261 phép cộng lịch sử bằng CPU. Có 344 lần gửi giả,
12 lần sửa và 4 lần đóng; cả trường hợp chỉ quản lý lệnh còn mở.
Giữ bộ nhớ và bộ lưu lịch sử xuyên các chiến lược; đã kiểm dùng
lại/tạo lại bộ lưu, bốn kiểu thứ tự mảng và lỗi chọn lịch sử.
Nguồn kiểm `b3-real-trading-loop-check-20261030-r2`: **0 lỗi, 0 cảnh báo**.
Phạm vi gốc `0x1a68e..0x1f501`; còn phần đầu/cuối điều phối,
khởi động, đầy đủ nhánh lỗi, ảnh bảng và phép so hai EA hoàn chỉnh.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-real-trading-loop-20261030-r2/comparison.json).

Đã nối nạp chiến lược → chuẩn bị → đánh giá thật trên cùng bộ nhớ:
`b3-setup-evaluation-20261030-r5` khớp **28/28 ca**, đủ 9 chiến lược,
cờ dời dừng theo đỉnh/đáy bật/tắt và các ca tạo biến thiên thông số.
Có 3.854 lời gọi, 20 lần gửi giả, 2 lần sửa; 4 ca đi tới nến mới,
bảng lịch sử và dọn kết quả. Mỗi ca chạy một chiến lược, trả về đúng
nơi gọi, dọn 8 chuỗi và khôi phục 15 thanh ghi; chưa là vòng nhiều
chiến lược hoặc EA đầy đủ. Trạng thái quyền dùng gốc giữ nguyên.

| Phần sửa | Bằng chứng gốc | Nguồn và cách kiểm |
|---|---|---|
| Giới hạn số vị thế | `0x6d2e4` | `Bot3EvaluationBridge.mqh` lấy từ cấu hình vừa nạp; so trước mỗi lời gọi. |
| Giờ cuối tuần, ngưỡng đổi số dư | `0x6d50c`, `0x6d618` | Nối từ chuẩn bị và chép ngược sau đánh giá; giữ chung giá trị giữa các bước. |
| Dừng lỗ theo `UseHL_TrailingSL` | So byte `0x1d6fa0` tại `0x1c385`/`0x1b23b` | `Bot3RuntimeProfile.mqh`: khi tắt, chiến lược chỉ số 2 dùng 600, chỉ số 3 dùng 700; khi bật dùng 700/800, trước điều chỉnh/tạo biến thiên. |

Nguồn kiểm `b3-setup-evaluation-check-20261030-r6` và 7 bộ biên
dịch kiểm các cách gọi cũ đều **0 lỗi, 0 cảnh báo**. Các hàm gọi
riêng vẫn mặc định cờ dời dừng bật như các phép kiểm cũ; đường
chuẩn bị → đánh giá truyền cờ thực tế.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-setup-evaluation-20261030-r5/comparison.json).

Đã kiểm phần đánh giá đến đoạn trả về thật:
`b3-observed-return-20261030-r1` khớp **57/57 ca**, 11.519 lời gọi,
93 yêu cầu gửi giả, 36 lần sửa và 11 lần đóng. Mỗi ca chạy đủ 8
lần giải phóng chuỗi tạm, khôi phục 15 thanh ghi và ngăn xếp đúng.
Giữ byte `0x744b0=1` từ bản chụp; chặn mọi ghi đè riêng lẻ và bốn
điểm vào quyền dùng. Nguồn kiểm biên dịch **0 lỗi, 0 cảnh báo**.
Còn nối chuẩn bị/vòng chiến lược, khởi động và so hai EA đầy đủ.
[Kết quả tại máy](bang-chung/kiem-quan-ly-vi-the/b3-observed-return-20261030-r1/comparison.json).
Bản ghép vòng trước đó chỉ biên dịch, chưa đủ bộ ghi thao tác;
đã giữ riêng trong bằng chứng, không dùng làm kết quả đối chiếu.

Đã kiểm trực tiếp byte `0x744b0` trong bản chụp gốc
`captures/luot-20261023-r1`: giá trị **1**, nền `0x17156250000`.
Tệp dữ liệu `00000171562a7000-program-data.bin` khớp SHA-256
`1d8c5ee1af972615461e71ede70b519d30bd876561cf96169606e4c9aeaab073`.
Phép ghép tiếp theo phải giữ nguyên trạng thái quan sát này; chưa
xem đây là bằng chứng đã khôi phục đầy đủ cơ chế quyền dùng.

Đã nối lịch tin tới trả về, chạy cả các thân lịch/tìm điểm vào/bảng:
**56/56 ca khớp**, 85.375 lời gọi; 284 trường, 2.800 ô bảng và 900 ô
lịch. Nguồn kiểm và bộ ghép 116 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo.
Còn quyền dùng hợp lệ, ảnh bảng, các nhánh lỗi và toàn EA.
[Bằng chứng mới](../danh-gia-doc-lap/startup-real-panels-bot3-20261029-r1/README.md),
[lượt lịch/điểm vào](../danh-gia-doc-lap/startup-news-entry-bot3-20261029-r1/README.md).

Đã nối đổi giờ/chọn tần suất, ngữ cảnh, chuẩn bị và đuôi:
**224/224 ca khớp**, 274 trường, dãy chỉ báo và 2.800 ô. Thân đổi
giờ/đổi tiền chạy thật; 114 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo.
Còn phần tài khoản/lịch tin phía trước, các thân tìm mức/bảng trong
phép kiểm nối và EA đầy đủ.
[Bằng chứng](../danh-gia-doc-lap/startup-selection-flow-bot3-20261029-r1/README.md).

Đã nối tạo trạng thái ban đầu, chuẩn bị và đuôi: **531/531 ca khớp**,
248 trường, dãy chỉ báo và 2.800 ô; không đặt lại dữ liệu ở điểm nối.
113 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo. Còn ghép phần chọn
tần suất/đổi giờ/đổi tiền phía trước và toàn EA.
[Bằng chứng](../danh-gia-doc-lap/startup-context-flow-bot3-20261029-r1/README.md).

Đã nối thân chuẩn bị đầu tới trả về: **233/233 ca khớp**, 234 trường,
2.800 ô và dãy chỉ báo. Ba ca lỗi riêng khớp loại lỗi/lời gọi trước
khi dừng. Cách gọi chuẩn bị cũ vẫn khớp **1.016/1.016 ca**; 112 tệp
`.mqh` biên dịch 0 lỗi, 0 cảnh báo. Còn phần đầu khởi động, các thân
tìm mức/bảng trong phép kiểm nối và toàn EA.
[Bằng chứng](../danh-gia-doc-lap/startup-preparation-flow-bot3-20261029-r1/README.md).

Đã nối đoạn sau chuẩn bị đầu tới trả về: **569/569 ca khớp**,
130 trường, 2.800 ô dữ liệu, 21.354 lần gọi. Đoạn giữa so riêng
**315/315 ca**. 111 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo. Hai hàm
tìm mức và ba hàm bảng được thay bằng bộ ghi trong phép kiểm nối;
còn ghép phần trước và toàn EA.
[Bằng chứng](../danh-gia-doc-lap/startup-post-preparation-bot3-20261029-r1/README.md).

Đã dựng đuôi khởi động từ bốn chuỗi ghi chú đến trả về:
**222/222 ca khớp**, 80 trường, 1.371 lần gọi. Giữ cổng quét lịch sử
riêng của bot 3; ba thân hàm bảng được thay bằng bộ ghi trong phép
kiểm này. 109 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo. Chưa ghép
toàn OnInit/EA. [Bằng chứng](../danh-gia-doc-lap/startup-tail-bot3-20261029-r1/README.md).

Đã chạy cả thân đổi giờ mùa hè và đổi tiền trong phần nối khởi động:
**344/344 ca khớp**, 18.982 lời gọi/thông báo; giữ chung 47 trường và
5 chuỗi. Biên dịch 0 lỗi, 0 cảnh báo. Còn chuẩn bị đầu/phần sau và
EA hoàn chỉnh. [Bằng chứng](../danh-gia-doc-lap/startup-selection-live-bot3-20261029-r1/README.md).

Đã nối đổi giờ và chọn tần suất với ngữ cảnh khởi động:
**233/233 ca khớp**, 47 trường, 5 chuỗi và 700 lần gọi phần chọn.
Toàn bộ 108 tệp `.mqh` biên dịch 0 lỗi, 0 cảnh báo. Phép kiểm cấp
kết quả hai hàm đổi giờ mùa hè/đổi tiền; chưa là toàn OnInit/EA.
[Phạm vi mới](../danh-gia-doc-lap/startup-selection-context-bot3-20261029-r1/README.md).

Đã phục hồi ngữ cảnh khởi động sau chọn tần suất, trước chuẩn bị đầu:
**298/298 ca khớp**, 17 trường, 5 chuỗi và 1.192 phép nhân CPU.
Giữ đúng bình luận, mã nhận diện, đuôi mã và trạng thái/kích thước
bảng. Nguồn/bộ ghép biên dịch 0 lỗi/cảnh báo. Chưa là toàn OnInit/EA.
[Phạm vi mới](../danh-gia-doc-lap/startup-context-bot3-20261029-r1/README.md).

Đã dựng phần khởi tạo ba lịch tin/chọn mốc chung **637/637 ca** và
nạp lịch dự phòng/hai cờ **108/108 ca**, so với mã gốc. Đã kiểm đủ
900 ô lịch, giữ nguyên đuôi mảng. Toàn bộ 106 tệp `.mqh` biên dịch
0 lỗi, 0 cảnh báo. Chưa có OnInit/EA hoàn chỉnh.
[Phần tin](../danh-gia-doc-lap/news-initialization-20261028-r1/README.md),
[lịch dự phòng](../danh-gia-doc-lap/builtin-news-initialization-20261028-r1/README.md).

Đã nối quét lệnh vào vòng chín chiến lược, đọc lại cờ sau chuẩn bị:
**5.563/5.563 ca** khớp ở các cổng/thứ tự/cờ, phần đánh giá được thay
bằng bộ ghi. Quét lệnh được so riêng **543/543 ca**. Toàn bộ 104 tệp
`.mqh` biên dịch 0 lỗi, 0 cảnh báo. Chưa có EA hoàn chỉnh.
[Phạm vi](../danh-gia-doc-lap/strategy-loop-bot3-20261028-r1/README.md).

Đã so thống kê sau từng chiến lược **2.160/2.160 ca** và nối với bước
chuẩn bị/đánh giá trong phép kiểm hai lượt có thay thân bằng bộ ghi.
[Phạm vi](../danh-gia-doc-lap/strategy-cycle-20261028-r1/README.md).

Đã so điều kiện nến H1 trước các chiến lược: **512/512 ca** khớp;
chưa nối bộ điều phối đầy đủ. [Phạm vi](../danh-gia-doc-lap/strategy-hour-20261028-r1/README.md).

Ngày 28/10, cập nhật mới: đã dựng giới hạn lỗ ngày **330/330 ca**
và điều kiện chạy theo giờ/nến **640/640 ca**, mỗi phần đều so với mã
gốc và có hai cách xử lý sai cố ý bị phát hiện. Ghép 97 tệp nguồn
biên dịch 0 lỗi, 0 cảnh báo. Còn điều phối đầy đủ, khởi tạo/sự kiện,
đối ảnh/menu và chạy cặp hai EA hoàn chỉnh; chưa đạt 100%.
[Bằng chứng lỗ ngày](../danh-gia-doc-lap/daily-loss-20261028-r1/README.md),
[bằng chứng giờ/nến](../danh-gia-doc-lap/dispatch-gate-20261028-r1/README.md).

Đã sửa và so **69 giá trị nối**, khớp **2.106/2.106 ca** với dữ liệu gốc
sau chuẩn bị. Chưa chạy liên tục toàn bộ phần đánh giá.
[Phạm vi](../danh-gia-doc-lap/preparation-bridge-20261028-r2.md).

Khối vốn/tài khoản khớp **616/616 ca**; [bằng chứng](../danh-gia-doc-lap/initial-state-20261028-r1.md).

Cổng khởi tạo hoạt động/chế độ kiểm thử đã biên dịch sạch; [phạm vi](../danh-gia-doc-lap/initialization-gate-20261028-r1.md).


Ngày 28/10, cập nhật mới: đã dựng toàn bộ hàm lịch sử theo chiến lược
`Bot3StrategyHistory.mqh`, giữ chung bộ lưu qua nhiều lần gọi: **270/270 ca**
và **4/4 nhánh lỗi dãy** khớp. Ghép 95 tệp biên dịch 0 lỗi/0 cảnh báo.
Đã sửa khác biệt phép cộng số không hợp lệ và đo riêng CPU thật; các
phép kiểm cũ có NaN cần rà lại trước kết luận 100%. Còn bộ điều phối
đầy đủ, khởi tạo, các sự kiện và chạy cặp EA.
[Bằng chứng mới](../danh-gia-doc-lap/strategy-history-20261028-r1/README.md).

Ngày 28/10, cập nhật mới: đã dựng toàn hàm tạo bảng trong `Bot3PanelCreation.mqh`,
so bản gốc **179/179 ca khớp**. Bảng dựng thật trên MT5 có
**50 đối tượng, 9 hàng chiến lược**; đã xem ảnh. Ghép 94 tệp
biên dịch 0 lỗi, 0 cảnh báo. Chưa so ảnh bảng với bản gốc; bộ cài đặt
thử có chữ tiêu đề ô bị cắt. Còn khởi tạo đầy đủ, điều phối ngoài,
ảnh menu và chạy cặp hai EA hoàn chỉnh; chưa đạt 100%.
[Bằng chứng tạo bảng](../danh-gia-doc-lap/panel-create-20261028-r1/README.md).

Các đoạn dưới là các mốc cũ, giữ lại để tra bằng chứng.

Ngày 28/10: đã sửa và so hàm dọn khi thoát **62/62 ca**, hàm tạo ô chữ
**172/172 ca**; đủ 80 đầu vào và nạp .set trong MT5 khớp
**800/800 giá trị**. Ghép toàn bộ 93 header biên dịch0lỗi/0cảnh báo.
Còn khởi tạo/điều phối ngoài, toàn bảng/ảnh menu và chạy cặp EA đầy đủ.
Chưa có EA hoàn chỉnh, chưa đạt100%.
[Bằng chứng mới](../danh-gia-doc-lap/panel-cell-20261028-r1/verification.json).

Đã ghép `Bot3EvaluationTradeFlow.mqh`: NFP/lãi suất/CPI → cuối tuần
→ chênh lệch/đặt lại/giới hạn → cổng/nến/mức giá → toàn vòng tạo lệnh.
**267/267ca khớp**, **32.649lần gọi dịch vụ**, các thân con chạy thật.
Nguồn/bộ kiểm0lỗi/0cảnh báo; đã audit riêng cổng dừng/cùng nến/tin nóng.
Lượt ghép dùngvolume0/rúttiềntắt. Còn phần đầu evaluator, khởi tạo,
thống kê/hiển thị/các sự kiệnEA và chạy cặp toàn bot.
[Phạm vi](../danh-gia-doc-lap/continuous-trade-flow-20261027-r1/SPEC.md).

Các mốc dưới đây giữ bằng chứng cũ; phần còn thiếu ghi tại từng mốc
không thay trạng thái hiện tại ở trên.

Đã ghép `Bot3EvaluationEntryLevels.mqh`: tin/cuối tuần/chênh lệch/
đặt lại/giới hạn → cổng vào → lưu thời gian nến và mức giá.
**1.128/1.128ca khớp**, so **22.926 lần gọi dịch vụ** và800ô bảng.
Nguồn trực tiếp/bộ kiểm0lỗi/0cảnh báo. Còn phát sinh lệnh phía sau,
thống kê/hiển thị/khởi tạo và toànEA; chưa chạy cặp toàn bot.
[Phạm vi](../danh-gia-doc-lap/entry-level-cache-20261027-r1/SPEC.md).

Đã ghép `Bot3EvaluationNewsAndOrders.mqh`: tin → cuối tuần →
lưu/hủy/đặt lại lệnh → kiểm soát số lệnh chờ. **989/989ca khớp**,
so **20.595 lần gọi dịch vụ**,500ô bảng và trạng thái trước mỗi dịch vụ.
Nguồn trực tiếp/bộ kiểm0lỗi/0cảnh báo. Còn cổng vào/cập nhật mức giá/
phát sinh lệnh phía sau, khởi tạo/hiển thị/toànEA.
[Phạm vi](../danh-gia-doc-lap/news-orders-20261027-r1/SPEC.md).

Đã ghép `Bot3NewsFridaySpreadRestoreFlow.mqh`: tin → cuối tuần →
lưu/hủy khi chênh lệch cao → đặt lại lệnh khi chênh lệch thấp.
**801/801ca khớp**, so **19.635 lần gọi dịch vụ**, gồm mở/gửi/thử lại/
báo lỗi và500ô bảng. Nguồn/bộ kiểm0lỗi/0cảnh báo. Còn giới hạn và
điều kiện vào lệnh phía sau, khởi tạo/hiển thị/toànEA.
[Phạm vi](../danh-gia-doc-lap/spread-restore-20261027-r1/SPEC.md).

Đã ghép `Bot3NewsFridaySpreadFlow.mqh`: tin → đóng cuối tuần →
lưu/hủy khi chênh lệch cao. **640/640 ca khớp**, so **18.809 lần gọi dịch
vụ** và 500 ô bảng; nguồn/bộ kiểm 0 lỗi/0 cảnh báo. Còn đặt lại lệnh
khi chênh lệch thấp, giới hạn và điều kiện vào lệnh; chưa là toànEA.
[Phạm vi](../danh-gia-doc-lap/high-spread-20261027-r1/SPEC.md).

Đã ghép `Bot3NewsFridayFlow.mqh`: tin → đóng cuối tuần, giữ chung
trạng thái và toàn thân đóng/hủy/gửi. **406/406 ca khớp**, so **15.736 lần
gọi dịch vụ**; nguồn trực tiếp/bộ kiểm 0 lỗi/0 cảnh báo. Chưa là toànEA;
còn nhánh chênh lệch giá/giới hạn và điều kiện vào lệnh phía sau.
[Phạm vi](../danh-gia-doc-lap/news-friday-20261027-r1/SPEC.md).

Đã ghép `Bot3NewsFilterPipeline.mqh`: NFP → lãi suất → CPI → chọn lịch,
chung trạng thái và hủy/đóng/gửi. **133/133 tình huống khớp**,
so **10.243 lần gọi dịch vụ** và trạng thái trước mỗi lần/cuối đoạn.
Nguồn trực tiếp/bộ kiểm biên dịch 0 lỗi/0 cảnh báo. Chỉ phần tin;
chưa là EA đầy đủ. [Phạm vi](../danh-gia-doc-lap/news-pipeline-20261027-r1/SPEC.md).

Đã dựng `Bot3ReleaseCalendars.mqh` lấy lịch lãi suất/CPI theo đúng
điều kiện gốc: **490/490ca thường +16/16ca lỗi mảng khớp** mỗi bot,
đủ mảng xuôi/ngược, mã dự phòng, lỗi5401và thông báo. Hai bản biên dịch0/0.
Còn ghép người gọi IR/CPI vào luồng tin; NFPđã có nguồn ghép riêng.
[Phạm vi](../danh-gia-doc-lap/remaining-news-calendars-20261027-r1/SPEC.md).

Đã ghép nguyên nhánh NFP trong `Bot3NfpFilter.mqh`: lịch kinh tế,
lịch dự phòng, kiểm giờ, hủy lệnh chờ và đóng vị thế qua gửi yêu cầu.
**107/107tình huống khớp**, so3.723lần gọi dịch vụ và trạng thái trước
mỗi lần/cuối nhánh; đã đi qua42lần gửi và17lần thân đóng vị thế.
Mã/bộ kiểm trực tiếp biên dịch0lỗi/0cảnh báo. Dữ liệu dịch vụ được cấp;
chưa là toànEA. [Phạm vi ghép](../danh-gia-doc-lap/nfp-filter-20261027-r1/SPEC.md).

Đã dựng `Bot3NewsSelector.mqh` chọn thời điểm và nhãn tin theo đúng
thứ tự đọc giờ máy chủ: **961/961ca khớp**, gồm946ca kiểm lại hàm số
cũ sau sửa phép nhân phút32bit. Đã so nhãn rỗng/NFP/Interest rates/CPI,
trạng thái đổi giữa lần đọc và tràn số. Nguồn trực tiếp/bộ kiểm0/0.
Nhánh NFP dự phòng đã có bằng chứng thêm về chuỗi ngày; chưa ghép hết.
[Phạm vi](../danh-gia-doc-lap/news-selector-20261027-r1/SPEC.md).

Đã dựng `Bot3PendingDistanceCancel.mqh` cho hai chiều hủy lệnh chờ
khi đủ khoảng cách: **698/698 ca khớp** (349ca mỗi chiều), chạy nguyên
thân hủy/gửi. Có ca thay giá/khoảng cách/vé giữa lần đọc; giữ giá tham
chiếu trước đọc giá lệnh và khoảng cách mới sau đó. Hai bản biên dịch0/0.
Còn nối điều kiện giờ tin/đóng vị thế trong evaluator.
[Phạm vi](../danh-gia-doc-lap/pending-distance-20261027-r1/SPEC.md).

Đã dựng `Bot3NfpCalendar.mqh` tìm lịch NFP thật theo hàm gốc:
**1.916/1.916 ca thường +8/8 ca mảng thiếu khớp**; có cả mảng đọc
xuôi/ngược, mã dự phòng, thứ tự dịch vụ và mã lỗi cuối. Nguồn trực tiếp
và bộ kiểm biên dịch0/0. Dữ liệu lịch được cấp; còn nối nhánh hủy/đóng
và lịch trực tuyến. [Phạm vi](../danh-gia-doc-lap/nfp-calendar-20261027-r1/SPEC.md).

Đã ghép `Bot3EvaluationResizeFlow.mqh`: cổng vốn → toàn bước tính
khối lượng/rút tiền/đổi tiền → tạo lại lệnh chờ qua xóa/mở/gửi thật.
**316/316 ca thường +2/2 ca chia0 khớp**; giữ chung chỉ số/mảng,
không đặt lại trạng thái giữa các phần. Bản nguồn trực tiếp và bộ kiểm
đều biên dịch0lỗi/0cảnh báo. Còn nối phía trước/sau và toànEA.
[Phạm vi](../danh-gia-doc-lap/resize-flow-20261027-r1/SPEC.md).

Đã phục hồi thêm toàn bước tính khối lượng `Bot3VolumeRuntime.mqh`:
**1039/1039 ca thường** khớp từng byte, **6/6 ca chia 0** dừng đúng,
so cả đọc lại dữ liệu, thứ tự/chuỗi thông báo, ghi vốn và toàn mảng khối lượng.
Nguồn gọi MT5 trực tiếp và bộ kiểm đều biên dịch 0 lỗi/0 cảnh báo.
Còn nối vào toàn bộ hàm đánh giá/EA; trạng thái ngay điểm lỗi sau
lần đọc dịch vụ cuối chưa được xuất đủ. [Phạm vi](../danh-gia-doc-lap/volume-runtime-20261027-r1/SPEC.md).

# bot-cua-toi-3

Đã dựng cổng thay đổi vốn trước bước tính khối lượng/tạo lại lệnh:
**973/973 ca thường,6/6 ca chia0 khớp**, biên dịch0lỗi/0cảnh báo.
Cổng bot3 giữ nguyên mốc vốn đã lưu, khácbot1. Chưa nối trọn bước
tính khối lượng với cổng này hoặc toànEA.
[Phạm vi](../danh-gia-doc-lap/resize-balance-gate-20261027-r1/README.md).

Đã viết vòng tạo lại lệnh chờ sau thay đổi khối lượng: **278/278 ca
khớp**, so đủ bảng200ô,35trường/4chuỗi và mọi dịch vụ/thông báo/chờ.
Thân xóa/mở/gửi chạy thật; đầu vào sau tính khối lượng và dịch vụ được
cấp. Biên dịch0lỗi/0cảnh báo; còn ghép cổng vốn/quản lý trước vòng và EA.
[Phạm vi và bằng chứng](phan-tich/chuong-trinh-chinh/pending-resize-20261027-r1/README.md).

Đã nối thêm bước dọn lệnh chờ giữa đầu đánh giá và bổ sung dừng/chốt:
**339/339 ca khớp**, gồm đầy đủ200ô bảng, đối số/chuỗi dịch vụ và
trạng thái yêu cầu. Các thân xóa/sửa/gửi chạy thật, câu trả lời MT5
được cấp; hai bản dựng đều0lỗi/0cảnh báo. Còn quản lý phía sau và EA đầy đủ.
[Phạm vi và bằng chứng](phan-tich/chuong-trinh-chinh/evaluation-order-cleanup-20261027-r1/README.md).

Đã nối đầu đánh giá qua vòng bổ sung dừng lỗ/chốt lời, thân sửa vị thế và
thân gửi: **1.172/1.172 ca khớp**, bốn thời điểm chụp đủ trường yêu cầu/
kết quả và chuỗi; biên dịch **0 lỗi/0 cảnh báo**. Cờ người gọi0 bỏ bước
dọn lệnh chờ trong lượt này; thân sửa/gửi chạy thật, dịch vụ được cấp.
Còn ghép bước dọn lệnh chờ, quản lý tiếp theo và toàn EA.
[Phạm vi và bằng chứng](../danh-gia-doc-lap/evaluation-stops-20261027-r1/README.md).

Đã viết tiếp từ đầu đánh giá qua giờ giao dịch, thông báo, cập nhật giá
và lịch hiện tại: **1.594/1.594 ca khớp**, gồm 31 giá trị và toàn bộ
thứ tự/đối số/chuỗi dịch vụ. Giữ đúng điều chỉnh giờ kết thúc gần nửa đêm,
nhánh không tìm thấy phiên đầu và tối đa 10 phiên. Hai bản dựng đều
**0 lỗi/0 cảnh báo**. Dữ liệu dịch vụ được cấp; chưa quét lệnh/vị thế,
chưa có EA đầy đủ. [Phạm vi và bằng chứng](phan-tich/chuong-trinh-chinh/evaluation-prelude-complete-20261027-r1/README.md).

Đã viết phần đầu đánh giá chiến lược: đọc thời gian, chọn chuỗi tên mã
và chọn nhánh tiếp theo. **432/432 ca khớp**, gồm 17 giá trị, chuỗi đầy đủ,
NULL/chuỗi rỗng và dịch vụ đổi ngày giờ báo lỗi. Biên dịch 0 lỗi/cảnh báo;
còn giao dịch và phần đánh giá phía sau; nhánh giờ giao dịch đã được so
trong lượt 1.594 ca ở trên.
[Nguồn và giới hạn](phan-tich/chuong-trinh-chinh/evaluator-prelude-20261027-r1/VERIFIED-HEAD.md).

Đã ghép nạp cấu hình → ghi chú/mã/đổi tiền → chuẩn bị: **2.106/2.106 ca khớp**,
so **132 giá trị và toàn bộ ghi chú lệnh**. Đã nối đúng cờ dùng chung
`1d6f28`, giữ hai lần đổi tiền và giá trị tham chiếu khi bật điều chỉnh khoảng cách.
Ba thân gốc chạy liên tục; biên dịch 0 lỗi/0 cảnh báo. Chưa có EA đầy đủ.
[Đặc tả và giới hạn](../danh-gia-doc-lap/strategy-setup-20261027-r1/SPEC.md).

Đã thêm phần ghi chú, mã nhận diện và đổi tiền trước khi chuẩn bị:
**1.818/1.818 ca khớp**, giữ cả nhánh đổi tiền hai lần và sửa Reference;
thêm **3/3 ca** chia 0 dừng đúng loại lỗi. Biên dịch 0 lỗi/0 cảnh báo.
Đây là đoạn đã so riêng, chưa ghép toàn bộ chương trình chính.
[Nguồn, bằng chứng và giới hạn](phan-tich/chuong-trinh-chinh/strategy-context-20261027-r1/SPEC.md).

Đã so nối nạp cấu hình với chuẩn bị dữ liệu: **2.106/2.106 ca khớp**, so
124 giá trị và đối số chỉ báo. Hai thân gốc dùng cùng bộ nhớ; tên mã/comment/
vốn vẫn được cấp, chưa nối EA chính.
[Bằng chứng và giới hạn](phan-tich/chuong-trinh-chinh/profile-preparation-20261027-r1/README.md).

Đã thêm khối nạp 9 cấu hình chạy ở trước bước chuẩn bị: **2.106/2.106 ca
khớp** mã gốc và MQL5, gồm hạt giống 32-bit, số dương/âm/NaN/vô cực,
6 điều chỉnh và kiểm không đổi các trường ngoài phạm vi; biên dịch **0 lỗi,
0 cảnh báo**. Kết quả hai bên cùng mã kiểm
`07e4175232b4be31eed89a3730243aa7032a0afe05805af854f5f34ad2c06925`.
Bộ kiểm mới tách đúng ô `0x6d2e4` khỏi `management_timeframe` tại `0x6d324`;
không còn dùng nhầm hai trường khi nối sang bước chuẩn bị.
Đây vẫn là một khối độc lập, chưa được gọi từ EA chính và chưa chứng minh
toàn bot. [Đặc tả và phép kiểm](phan-tich/chuong-trinh-chinh/profile-parameters-20261026-r1/README.md).

Mới thêm đoạn đặt lệnh sau khi đã có giá cơ sở: **332/332 ca khớp**,
biên dịch **0 lỗi/0 cảnh báo**, giữ đúng thử lại và ghi bảng. Claude
viết mã/bộ kiểm, Codex so với bản gốc. Chưa ghép toàn EA.
[Phạm vi](../PHAN-TICH-DAT-LENH-TRONG-MAIN-BOT-3.md).

Mới thêm khối chuẩn bị cài đặt chiến lược: **1.016/1.016 ca thường khớp**,
so76giá trị, biên dịch **0 lỗi/0 cảnh báo**. Còn các nhánh lỗi, dữ liệu
đầy đủ và ghép EA. [Phạm vi](../PHAN-TICH-CHUAN-BI-BOT-3.md).
Đã so thêm18/18ca chia0: khớp loại lỗi và dừng, chưa so mọi trạng thái
trước lỗi. Biên dịch với `-CheckFloatingPointDividers` để giữ cách dừng
của bản gốc;1.016ca thường vẫn khớp, chưa là EA hoàn chỉnh.


Đã kiểm cả vòng quản lý mua/bán thật/ảo: **364/364 ca khớp**,
biên dịch **0 lỗi, 0 cảnh báo**. Có nhiều vị thế, đổi chế độ giữa vòng,
lấy giá thất bại, sửa/đóng lỗi, vé64bit và bộ đếm tràn.
Bốn hàm mức dừng/chốt/chờ/ghi giờ đã chạy thân thật;
sửa và kiểm đóng vẫn được cấp trả lời;
**chưa ghép đủ EA hoặc chạy hai bot hoàn chỉnh**.
[Phạm vi mới và phần còn thiếu](../PHAN-TICH-GHEP-QUAN-LY-BOT-3.md).

Mới kiểm dời chốt lời thật mua/bán: **994/994 ca khớp**,
biên dịch **0 lỗi, 0 cảnh báo**. Claude viết hai thân hàm và bộ kiểm;
Codex đối chiếu, giữ nguyên thân rồi ghép. Hàm sửa/đóng và khối báo lỗi
được cấp trả lời; chưa phải toàn quản lý hoặc EA.
[Phạm vi mới](../PHAN-TICH-NHANH-THAT-BOT-1-3.md).

Mới thêm phần cuối nhánh ảo: **1.304/1.304 ca** cao/thấp, khóa/bộ đếm
và **296/296 ca** lưu hai bảng khớp; nhóm dời dừng thật theo thời gian
khớp **492/492 ca** phần tính/gọi sửa. Tất cả biên dịch sạch. Phần báo
lỗi và hàm sửa được cấp trả lời trong bộ 492; chưa phải toàn bot.
[Phạm vi mới](../PHAN-TICH-KET-THUC-AO-BOT-1-3.md).

Mới thêm xử lý khởi đầu mức dừng/chốt ảo và cập nhật chốt ảo:
**696/696 ca khớp** mã máy gốc/MQL5; biên dịch **0 lỗi, 0 cảnh báo**.
Các hàm con được cấp kết quả tại ranh giới gọi. Còn phần cuối nhánh
ảo, nhánh thật, vòng ngoài và EA chính; chưa chạy cặp hai bot đầy đủ.
[Phạm vi và bằng chứng](../PHAN-TICH-QUAN-LY-BOT-3-20261025.md).

Đã dựng năm hàm bảng dừng/chốt ảo: 291/291 ca thường khớp mã gốc,
MQL5 và máy đo quá khứ riêng; hai ca lỗi mảng khớp loại lỗi/trạng thái.
Biên dịch 0 lỗi/cảnh báo. So cả 2.500 số trong hai bảng, mảng vé và
thứ tự lời gọi; dữ liệu vị thế/giờ được cấp. Chưa ghép quản lý hoặc
EA đầy đủ, chưa kiểm vòng đời và lỗi tài khoản thật.
[Tiến độ, nguồn và bằng chứng](TIEN-DO-LUONG-20261025.md).

Đã dựng hàm sửa dừng lỗ/chốt lời vị thế theo vé `0x32a90`: kiểm
chương trình dừng, chọn vé, tạo yêu cầu sửa rồi gửi/thông báo.
1.596/1.596 ca khớp mã gốc/MQL5/máy đo quá khứ (83 ca dừng, 33 ca chọn
vé thất bại, 1.480 ca gửi), chạy đủ 196/196 lệnh máy; biên dịch 0 lỗi/
cảnh báo. Truy vấn/kết quả gửi được cấp. Còn 21 nơi gọi và giá trị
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

Đã dựng dọn bảng 100 hàng và kiểm giới hạn lệnh: 215/215 ca khớp cả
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
Bản đồ có đủ 82 hàm trong bản chụp. Đã nối 80 dòng cài đặt với vị trí
lưu và mặc định: 720/720 lần đối chiếu khớp. Đã đọc trực tiếp nhãn nhìn
thấy và bốn menu/17 lựa chọn. Còn kiểu/phạm vi, tác dụng đầy đủ và tài nguyên.
[Bảng cài đặt](../PHAN-TICH-CAI-DAT-BOT-1-3.md).

Đã dựng phần nạp vốn/tên lưu/mốc thời gian, 616/616 ca khớp mã gốc;
biên dịch 0 lỗi, 0 cảnh báo. [Menu và khởi động](../PHAN-TICH-MENU-VA-KHOI-TAO-BOT-1-3.md).

Hai đoạn chọn chiến lược khớp 7.724 ca phân tích với mã gốc, gồm đủ 512
tổ hợp bật/tắt thủ công. Nguồn `Bot3StrategySelection.mqh` khớp lại
7.724/7.724 ca; [báo cáo nguồn mới](../PHAN-TICH-CHON-CHIEN-LUOC-MQL5-BOT-1-3.md).
[Kết quả mã gốc](../PHAN-TICH-CHON-CHIEN-LUOC-BOT-3.md).

Phần vốn vừa ghép khớp 1.883/1.883 ca; kiểm ký quỹ khớp 1.141/1.141 ca.
[Bằng chứng](../PHAN-TICH-LUONG-VON-VA-KY-QUY-BOT-1-3.md).

Chưa có EA MQL5 hoàn chỉnh. Đã xuất 82 hàm từ bảng mã mới và dựng lại
hai hàm mức giá; 1.104/1.104 ca so với đoạn mã gốc trùng kết quả.

Lượt tiếp đã thêm xác nhận mức giá, lọc lệnh chờ gần và bảng tham số gốc
của 9 chiến lược: 1.096/1.096 ca mới và 54/54 giá trị khớp.
Xem [kết quả phần mới](../PHAN-TICH-VAO-LENH-BOT-1-3.md).

Lượt mới nhất thêm tính khoảng cách/thời hạn và bảng cơ bản của từng
chiến lược: 1.034/1.034 ca, 9/9 bảng khớp; biên dịch 0 lỗi, 0 cảnh báo.
Xem [phạm vi và nguồn mới](../PHAN-TICH-DIEU-CHINH-BOT-1-3.md).

Đã ghép thêm đổi tiền tệ với tính khối lượng: 966/966 ca khớp; phần đổi
tiền riêng khớp 1.530/1.530 ca. [Bằng chứng và giới hạn](../PHAN-TICH-KHOI-LUONG-BOT-1-3.md).

Đã dựng cập nhật vốn sau khi rút tiền: 915/915 ca khớp; ghi/đọc qua hai
lần mở MT5 riêng đạt. [Kết quả mới](../PHAN-TICH-RUT-TIEN-BOT-1-3.md).

- [Phân tích và giới hạn](../PHAN-TICH-BOT-1-3.md)
- [Nguồn mức giá](source/MQL5/Include/bot-cua-toi-3/Bot3PriceLevels.mqh)
- [Bộ kiểm MQL5](source/MQL5/Scripts/bot-cua-toi-3/Bot3PriceLevelsCheck.mq5)
- [Mã C trung gian hiện hành](phan-tich/luot-20261023-data/ma-trung-gian-day-du.c)
- [Danh sách hàm](phan-tich/luot-20261023-data/danh-sach-ham.json)
- [Kết quả kiểm](bang-chung/kiem-muc-gia/gia-20261023-r1/comparison.json)

Hàm `0xc30` được xuất riêng sau lần quá thời gian và ghép vào bản C đầy
đủ. Tệp gốc, phần bổ sung và mã kiểm tra đều được giữ trong thư mục phân tích.

Đã dựng hàm sắp xếp hai mảng lịch sử `Bot3HistorySort.mqh` tại `0x557f0`.
Lượt `history-sort-20261025-r1` khớp 512/512 ca thường với mã gốc,
biên dịch 0 lỗi/0 cảnh báo. Ca lỗi, nơi gọi, phần tổng hợp lịch sử,
khởi động lại và toàn EA chưa kiểm.

Đã ghép phần đầu quản lý vị thế và ba nhánh dời dừng ảo do Claude viết.
Phần đầu khớp 636/636 ca sau đối chứng phép tính NaN trên CPU; ba nhánh
khớp 560/560 ca, biên dịch 0 lỗi/0 cảnh báo. Đây là kiểm từng phần,
hàm sửa/kiểm đóng còn được chặn ở ranh giới, chưa có EA hoàn chỉnh.
[Bằng chứng và giới hạn](../PHAN-TICH-QUAN-LY-BOT-3-20261025.md).
