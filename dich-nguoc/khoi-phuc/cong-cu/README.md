- `kiem-von-va-giao-dich-bot-1.py generate | prepare|mql5|original|compare RUN`: nối vốn/rút tiền/mức vốn cao nhất/vốn đặt tay/cờ nến từ `0x11176` qua giờ và giao dịch tới trả về. Giữ dấu vết chung, thời gian rút tiền và lỗi giữa các phần. `mql5` cần `--build BUILD`; không ghi biến MT5 hoặc gửi lệnh thật. Chưa gồm cổng đầu/quyền dùng, khởi động và toàn EA.
- `kiem-gio-va-giao-dich-bot-1.py generate | prepare|mql5|original|compare RUN`: nối giờ vào toàn đoạn `0x1128e..0x16da0`, cùng máy/vùng nhớ/cấp chuỗi; đồng bộ UTC cho bộ lọc tin. So cả kênh giờ và kênh giao dịch, cả điểm nối và kết thúc. `mql5` cần `--build BUILD`; `reuse-mql5 RUN OLD` kiểm nguồn/ca/bản dựng/tệp trước dùng lại. Chưa gồm vốn/quyền dùng phía trước, khởi động hoặc toàn EA.
- `kiem-chon-gio-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy điều khiển chọn giờ `0x1128e..0x11bd6` với nguyên thân mùa hè Mỹ/lấy giờ; so cache, thử lại, 9 trường và mọi lời gọi. `mql5` cần `--build BUILD`; chưa nối vốn/quyền dùng trước đó hoặc chặn lỗ ngày phía sau. Kiểm nguồn Git bằng `kiem-ban-git-quan-ly.py --controller-run 1:RUN`.
- `kiem-gio-chuan-bot-1-3.py prepare|mql5|original|compare BOT RUN`: so nguyên hàm lấy độ lệch giờ, gồm WebRequest/đọc phản hồi/tính giờ/thông báo và chuỗi tạm. `mql5` cần `--build BUILD`; `reuse-mql5 BOT RUN --reference OLD` kiểm đúng nguồn/ca/bản dựng/tệp trước dùng lại. Mạng/hộp thoại được thay bằng phản hồi cấp, chuỗi/ngày giờ đo từ MQL5; chưa ghép toàn EA hoặc kiểm lỗi cấp phát. Kiểm nguồn Git bằng `kiem-ban-git-quan-ly.py --clock-run BOT:RUN`.
- `kiem-lo-ngay-toan-luong-bot-3.py generate | prepare|mql5|original|compare RUN`: nối chặn lỗ ngày từ `0x19084` qua H1/hai đường và trả về thật. Nhánh vượt ngưỡng chạy nguyên phần đóng/xóa chèn thẳng `0x1938c..0x19a1c`, rồi thoát `0x1fb27..0x1fb77`. `mql5` cần `--build BUILD`; `reuse-mql5 RUN REFERENCE` yêu cầu nguồn/ca/bản dựng/mã băm khớp. Chưa gồm phần trước, khởi động hoặc toàn EA.
- `kiem-gioi-han-lenh-bot-2.py prepare|mql5|original|compare RUN`: chạy hàm gốc `0x3d640` và MQL5 với cùng giới hạn/tổng lệnh/mã lỗi được cấp; so ép số, thứ tự gọi và mã lỗi đo thật sau hàm. `mql5` cần `--build BUILD`; chỉ dùng MT5 bot 3 riêng. Kiểm nguồn Git bằng `kiem-ban-git-khoi-luong-bot-2.py --order-limit`; chưa ghép bên gọi hoặc toàn EA.
- `kiem-lo-ngay-toan-luong-bot-1.py generate | prepare|mql5|original|compare RUN`: nối chặn lỗ ngày từ `0x11bd6` tới trả về, gồm đóng vị thế/xóa lệnh chờ thật, thoát sớm hoặc tiếp tục H1/hai đường/bảng cuối. `mql5` cần `--build BUILD`; `reuse-mql5 RUN REFERENCE` chỉ dùng lại dữ liệu đúng nguồn/ca/bản dựng/mã băm. Đối số/trạng thái đầu và phản hồi dịch vụ được cấp; chưa gồm phần trước, khởi động hoặc toàn EA.
- `kiem-gio-hai-duong-giao-dich-bot-1.py generate | prepare|mql5|original|compare RUN`: nối kiểm nến H1 từ `0x11ed7` qua cả hai đường tới bảng/số dư/trả về; so giờ cũ, lần đọc đầu/thứ hai và thay đổi tên mã giữa hai lần đọc. `mql5` cần `--build BUILD`; `reuse-mql5 RUN REFERENCE` chỉ dùng lại kết quả có nguồn/ca/bản dựng/tệp đúng mã băm, qua liên kết cứng không sửa tệp. Chưa gồm phần trước, khởi động hoặc toàn EA.
- `kiem-hai-duong-giao-dich-bot-1.py generate | prepare|mql5|original|compare RUN`: nối cả đường vòng chiến lược và đường trực tiếp `0x12004` tới bảng/số dư/trả về; kiểm chỉ số 0, 8 lần dọn chuỗi và 15 thanh ghi khi đánh giá trực tiếp trả về. `mql5` cần `--build BUILD`. Giữ cùng trạng thái sau điểm đầu; trạng thái chuẩn bị/phản hồi dịch vụ được cấp. Chưa gồm phần trước `0x11f3f`, khởi động hoặc toàn EA.
- `kiem-gio-hai-duong-giao-dich-bot-3.py generate | prepare|mql5|original|compare RUN`: nối kiểm nến H1 trước chọn mã, giữ giá trị so lần đầu và giá trị lưu lần hai qua toàn đoạn tới trả về. `mql5` cần `--build BUILD`; `reuse-mql5 RUN REFERENCE` chỉ dùng lại kết quả khi nguồn, ca, bản dựng và mã băm tệp khớp, bằng liên kết cứng không sửa tệp. Chưa gồm phần trước `0x194ef`, khởi động hoặc toàn EA.
- `kiem-hai-duong-giao-dich-bot-3.py generate | prepare|mql5|original|compare RUN`: cả đường vòng chiến lược và đánh giá trực tiếp `0x19d03`, nối tới bảng/số dư/trả về. Giữ cùng trạng thái trong đường đã chọn; trạng thái chuẩn bị đầu vào được cấp trước vùng đang kiểm. `mql5` cần `--build BUILD`; chưa nối khởi động/phần trước `0x19550` hoặc toàn EA.
- `kiem-luong-giao-dich-da-chon-bot-3.py generate | prepare|mql5|original|compare RUN`: chọn mã từ `0x19550`, dọn bảng dừng/chốt ảo tùy cờ, chạy vòng/lịch sử/bảng thật tới trả về. Giữ cả chuỗi bổ sung `0x6d200` và mã lỗi rỗng/NULL. `mql5` cần `--build BUILD`; chỉ đường mã được nhận diện, chưa gồm nhánh trực tiếp/phần trước đó hoặc toàn EA.
- `kiem-vong-giao-dich-duoi-that-bot-3.py generate | prepare|mql5|original|compare RUN`: nối vòng thật đến bảng/số dư và trả về `0x1fb77`, chạy nguyên hai thân bảng cuối. Kiểm ngăn xếp/15 thanh ghi, nến M5, 9 hàng và bộ đếm số dư. Khung gọi cấp trước vòng, không đặt lại ở điểm nối; `mql5` cần `--build BUILD`. Chưa gồm phần đầu điều phối, khởi động hoặc toàn EA.
- `kiem-vong-giao-dich-that-bot-3.py generate | prepare|mql5|original|compare RUN`: vòng thật `0x1a68e..0x1f501`, gồm quét lệnh còn mở, 9 chiến lược, chuẩn bị/đánh giá/lịch sử/sắp xếp và trả về. Giữ chung dữ liệu và bộ lưu lịch sử; so trước từng dịch vụ. `mql5` cần `--build BUILD`. Chưa gồm phần đầu/cuối điều phối, khởi động hoặc toàn EA.
- `kiem-chuan-bi-danh-gia-that-bot-3.py generate | prepare|mql5|original|compare RUN`: nối nạp cấu hình/chuẩn bị/đánh giá và trả về cùng bộ nhớ; `mql5` cần `--build BUILD`. Giữ byte quyền dùng gốc, chặn bốn điểm quyền; so cả cờ dời dừng theo đỉnh/đáy và dữ liệu sau chuẩn bị. Mỗi ca một chiến lược; dữ liệu dịch vụ được cấp, chưa là vòng nhiều chiến lược hoặc toàn EA.
- `kiem-danh-gia-tra-ve-bot-3.py generate | prepare|mql5|original|compare RUN`: đánh giá bot 3 tới trả về thật `0x2291f`, kiểm dọn 8 chuỗi, 15 thanh ghi và ngăn xếp. Giữ nguyên byte `0x744b0` từ bản chụp đã băm; chặn ghi đè và bốn điểm quyền dùng. `mql5` cần `--build BUILD`; chưa là phép ghép chuẩn bị/vòng chiến lược hoặc toàn EA.
- `kiem-luong-giao-dich-da-chon-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy phần chọn mã, dọn bảng tùy cờ, vòng chiến lược/lịch sử/bảng thật tới trả về; `mql5` cần `--build BUILD`. Dữ liệu khởi tạo hai phía được chiếu trước điểm đầu; không đặt lại tại các điểm nối. Chỉ đường mã đã nhận diện, chưa gồm nhánh trực tiếp/phần trước `0x11f3f` hoặc toàn EA.
- `kiem-vong-giao-dich-bang-that-bot-1.py generate | prepare|mql5|original|compare RUN`: thêm nguyên hai thân bảng mở/đóng vào vòng thật và phần cuối; kiểm cùng bộ nhớ, thứ tự dịch vụ, ngăn xếp/thanh ghi khi bảng và hàm điều phối trả về. `mql5` cần `--build BUILD`; chưa gồm phần đầu chọn mã/dọn bảng, ảnh vẽ thật hoặc toàn EA.
- `kiem-vong-giao-dich-duoi-that-bot-1.py generate | prepare|mql5|original|compare RUN`: nối vòng thật tới phần cuối bảng/số dư và trả về `0x16da0`; `mql5` cần `--build BUILD`. Khung gọi được cấp trước vòng, không đặt lại tại điểm nối; hai thân bảng cuối ghi đầy đủ đối số/thay đổi kiểm tra. `tao-bo-kiem-vong-giao-dich-duoi-that-bot-1.py` sinh mã ghi MQL5 cho công cụ này. Chưa gồm phần đầu điều phối hoặc toàn EA.
- `kiem-vong-giao-dich-that-bot-1.py prepare|mql5|original|compare RUN`: nối thân nạp/chuẩn bị/đánh giá/lịch sử thật trong vòng `0x12424..0x16730`, giữ bộ nhớ giữa chiến lược; `mql5` cần `--build BUILD`. Chưa gồm phần trước/sau vòng hoặc toàn EA. `reuse-mql5 RUN REFERENCE` dùng lại tệp bằng liên kết cứng chỉ khi nguồn/ca/bản dựng/mã kết quả khớp; không sửa tệp đã liên kết.
- `kiem-gui-lenh-bot-2.py prepare|mql5|original|compare RUN`: nguyên thân gửi/thông báo/chuỗi bot 2, so yêu cầu/kết quả/mã lỗi và thứ tự dịch vụ. `mql5 RUN --build BUILD` chạy trước `original`; dùng MT5 bot 3 riêng, phản hồi gửi được cấp, không gửi lệnh thật. Kiểm bản Git bằng `kiem-ban-git-khoi-luong-bot-2.py --send` cùng các tham số có sẵn.
- `kiem-gio-chien-luoc-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: so thời điểm nến giờ trước các chiến lược; `mql5` cần `--build BUILD`. Chỉ kiểm đoạn điều kiện giờ, thời gian và thay đổi trong lời gọi được cấp.
- `kiem-vong-chien-luoc-bot-1.py generate | prepare|mql5|original|compare RUN`: so liên tục tám cổng bật/tắt và thứ tự gọi; mỗi thân chiến lược được thay bằng bộ ghi. `mql5` cần `--build BUILD`.
- `kiem-vong-chien-luoc-bot-3.py generate | prepare|mql5|original|compare RUN`: quét lệnh → chín cổng → cờ sau chuẩn bị; phía gốc bỏ qua phần nạp/chuẩn bị và thay đánh giá bằng bộ ghi. `mql5` cần `--build BUILD`.
- `kiem-lenh-con-lai-bot-3.py generate | prepare|mql5|original|compare RUN`: toàn bộ quét đánh dấu chiến lược còn lệnh; so từng dịch vụ và trạng thái, phản hồi dịch vụ được cấp. `mql5` cần `--build BUILD`.
- `kiem-thong-ke-chien-luoc-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: so các đoạn ghi tổng/trung bình sau từng chiến lược. Kết quả và thay đổi số đếm của hàm lịch sử được cấp; `mql5` cần `--build BUILD`.
- `kiem-noi-thong-ke-chien-luoc-bot-1-3.py generate BOT | run BOT RUN --build BUILD`: kiểm nối chuẩn bị/đánh giá/thống kê qua hai lần gọi; thân đánh giá và lịch sử được thay bằng bộ ghi.
- `kiem-lo-ngay-bot-1-3.py prepare|mql5|original|compare BOT RUN`: toàn nhánh lỗ ngày, 330ca mỗi bot; `mql5` cần `--build BUILD`. Có nguyên thân đóng/xóa/gửi và số học CPU thật; chưa là toàn điều phối/EA.
- `tao-bo-kiem-lo-ngay.py BOT`: tạo hai bộ ghi MQL5 từ bộ ghi cuối tuần hiện có, kiểm chặt đầu vào và giữ phản hồi dịch vụ.
- `kiem-cong-dieu-phoi-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: cổng giờ/nến từ điểm vào hàm ngoài thật, 640ca mỗi bot; `mql5` cần `--build BUILD`. Dừng trước cờ hoạt động/kiểm quyền dùng.
- `kiem-thu-tu-khoi-tao-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: so cờ và thứ tự đọc tài khoản/kiểm thử; kết quả quyền được cấp, `mql5` cần `--build BUILD`.
- `kiem-khoi-tao-tin-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: ba lượt lấy lịch, thông báo và chọn mốc tin khi khởi tạo; kết quả lịch/chuỗi ngày được cấp, chưa phải toàn OnInit. `mql5` cần `--build BUILD`.
- `kiem-du-lieu-lich-tin-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: lấy các mốc nguyên bản từ lệnh ghi hằng rồi kiểm 900 ô lịch và hai cờ. `mql5` cần `--build BUILD`.
- `kiem-ngu-canh-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: ngữ cảnh/bộ đếm/bảng/đuôi mã trước chuẩn bị đầu; bốn phép nhân dùng CPU, chuỗi và mã lỗi so đầy đủ. Các giá trị nối từ phần vốn được cấp; `mql5` cần `--build BUILD`.
- `kiem-ngu-canh-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: ngữ cảnh bot 3 sau chọn tần suất, `0x3ce6..0x4580`; kiểm đúng địa chỉ nền, 17 trường, 5 chuỗi và bốn phép nhân CPU. `mql5` cần `--build BUILD`; chưa chạy phần trước/chuẩn bị/toàn EA.
- `kiem-noi-chon-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: nối đổi giờ/chọn tần suất với ngữ cảnh `0x3840..0x4580`, so 47 trường, 5 chuỗi và trạng thái mỗi lần gọi. `mql5` cần `--build BUILD`; kết quả hai hàm mùa hè/đổi tiền được cấp, chưa kiểm quyền/chuẩn bị/toàn EA.
- `kiem-noi-ham-that-chon-khoi-dong-bot-3.py prepare|mql5|original|compare RUN`: chạy cả thân mùa hè/đổi tiền trong phần nối trên; chạy `mql5 RUN --build BUILD` trước `original` để lấy kết quả lịch/chuỗi/phép chia dư từ MT5 riêng. Kiểm từng đối số, số lần vào thân và trạng thái chung; chưa kiểm chia 0/cấp phát lỗi hoặc toàn EA.
- `kiem-ma-gia-dieu-phoi-bot-1.py generate | prepare|mql5|original|compare RUN`: chọn đường theo 11 mẫu mã giá và chép mã đang xử lý; dừng trước đánh giá trực tiếp hoặc dọn bảng/vòng chiến lược. `mql5` cần `--build BUILD`; không chạy phần quyền dùng.
- `kiem-noi-ma-gia-don-bang-bot-1.py generate | prepare|mql5|original|compare RUN`: nối phần chọn mã với thân dọn bảng `0x18790`; dừng tại `0x12004` hoặc `0x12424`. So 1.500 ô, cả mảng lệnh, chuỗi NULL/rỗng và mã lỗi đầu/cuối. `mql5` cần `--build BUILD` và chạy trước `original`; chưa chạy đánh giá/vòng chiến lược/toàn EA.
- `kiem-noi-don-bang-vong-bot-1.py generate | prepare|mql5|original|compare RUN`: nối thêm 8 cổng chiến lược tới `0x16730`; so bảng/vé/mã giá ở mỗi lần gọi và các cờ đổi trong dọn bảng/giữa chiến lược. Thân chiến lược được thay bằng bộ ghi; đường đánh giá trực tiếp dừng ở `0x12004`. `mql5` cần `--build BUILD` và chạy trước `original`.
- `kiem-noi-vong-duoi-bot-1.py generate | prepare|mql5|original|compare RUN`: nối chọn mã giá, đủ 256 tổ hợp cổng chiến lược và đuôi bảng/số dư đến trả về thật. Thân chiến lược và hai bảng dùng bộ ghi; phần ghi ô bảng chạy thật, dọn bảng ảo tắt. Kiểm chung mảng/số dư/mã giá, kể cả bản sao chuẩn bị còn cũ; không phải toàn EA. `mql5` cần `--build BUILD`, chạy trước `original`; bằng chứng lưu tại máy, không đưa vào Git.
- `kiem-chuan-bi-danh-gia-that-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy nguyên phần nạp/ngữ cảnh/chuẩn bị và thân đánh giá trên cùng bộ nhớ, rồi kiểm trả về nơi gọi. Có tạo lệnh chờ hai chiều, sửa/đóng, gửi lỗi/gửi lại và thông báo ký quỹ; mọi phản hồi MT5 được cấp. Mỗi ca chỉ có một chiến lược, chưa ghép vòng lịch sử chung hoặc toàn EA. `mql5` cần `--build BUILD`, chạy trước `original`. Tệp được nén khi tạo; băm/sao chép đọc từng khối 8 MiB, băng dữ liệu được ánh xạ để tránh sao chép toàn bộ vào RAM. Chỉ lưu bằng chứng tại máy.
- `kiem-tra-ve-danh-gia-bot-1.py REFERENCE_RUN NEW_RUN`: dùng lại kết quả MQL5 đã kiểm mã băm, chạy thân đánh giá qua đuôi thật; so 8 lần dọn chuỗi, 15 thanh ghi và vị trí trả về. Giữ nguyên trạng thái quyền đã quan sát; chưa là vòng nhiều chiến lược hoặc toàn EA.
- `kiem-vong-chuan-bi-that-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy nguyên nạp cấu hình/ngữ cảnh/chuẩn bị và thống kê từ `0x12424..0x16730`, giữ trạng thái qua nhiều chiến lược; 127 giá trị/chuỗi/mảng mỗi lần. `mql5` cần `--build BUILD`; đánh giá/lịch sử dùng bộ ghi, chưa ghép đoạn chọn mã/dọn bảng hoặc toàn EA.
- `kiem-vong-lich-su-that-bot-1.py generate | prepare|mql5|original|compare RUN`: thay bộ ghi lịch sử trong vòng trên bằng thân `0x1efa0` và sắp xếp thật; so bộ nhớ và hai mảng trước từng dịch vụ/sau mỗi lần trả về. `mql5` cần `--build BUILD`; mã ghi dịch vụ được kiểm SHA trước mã gốc và lúc so. Thân đánh giá vẫn là bộ ghi; chưa là toàn EA.
- `kiem-danh-gia-trang-thai-goc-bot-1.py generate | prepare|mql5|original|compare RUN`: thân đánh giá tới bảng/thoát, giữ nguyên hai byte `0x6216c/0x67470` từ bản chụp đã băm; chặn ghi đè và bốn điểm vào quyền. `mql5` cần `--build BUILD`; không kiểm lại quyền hoặc xác nhận toàn EA.
- `kiem-duoi-dieu-phoi-bot-1.py generate | prepare|mql5|original|compare RUN`: kiểm đoạn `0x16730..0x16da0`, cập nhật hàng bảng và số dư mỗi hai lượt, 77 trường/chuỗi/lỗi. `mql5` cần `--build BUILD`; hai thân bảng mở/đóng được thay bằng bộ ghi, chưa là toàn EA. Bằng chứng lưu cục bộ trong `bang-chung/kiem-quan-ly-vi-the/RUN`.
- `kiem-danh-sach-cai-dat-bot-2.py`: đọc báo cáo/cấu hình chụp đúng EX5, kiểm mã tệp và trích 70 dòng (8 tiêu đề/62 cài đặt). Khi JSON đã tồn tại chỉ đối chiếu, không ghi đè. Kiểu/mặc định/RVA chưa có bằng chứng giữ `null`; không tạo nguồn MQL5 dựa trên suy đoán.
- `kiem-khoi-luong-hop-le-bot-2.py prepare|mql5|original|faults|compare RUN`: so hàm kiểm khối lượng gốc, thông báo đầy đủ/mã lỗi cuối và dữ liệu trước lỗi chia 0. `mql5` và `faults` cần `--build BUILD`; chạy MQL5 trước mã gốc để đo chuỗi số. Chỉ dùng MT5 bot 3 riêng; không gửi lệnh.
- `kiem-ban-git-khoi-luong-bot-2.py --run RUN --build BUILD --all-headers BUILD --manifest FILE [--ref HEAD]`: kiểm nguồn Git đúng byte, biên nhận, kết quả thường/lỗi và EX5 bot 2; mặc định đọc phần đã chọn để lưu Git.
- `kiem-tinh-khoi-luong-bot-2.py prepare|original|mql5|compare RUN`: kiểm số học của hàm tính khối lượng, 6 trạng thái/3 bộ đếm và ô mảng 0/3/7; `mql5` cần `--build BUILD`. Kết quả đổi tiền được cấp, tắt điều chỉnh sau rút tiền; `false` chỉ biểu diễn lỗi số học, không phải MQL5 dừng thật. Kiểm Git bằng công cụ trên thêm `--arithmetic`.
- `chay-chup-bot-1-3.py 1 RUN --disable-strategies`: chạy EX5 gốc trong máy thử riêng, tắt tám chiến lược và chờ bảng đã khởi tạo trước khi chụp; không sửa EX5.
- `doc-dau-vao-khoi-dong-bot-1.py CAPTURE_RUN`: đọc 54 trường chuẩn bị từ bản chụp thật, kiểm mã băm/vị trí/cờ tắt; giữ rõ chuỗi chưa có trong bản chụp.
- `kiem-mac-dinh-dau-vao-bot-1.py generate CAPTURE_RUN | run TEST_RUN --capture CAPTURE_RUN --build BUILD`: tạo/kiểm 41 giá trị nội bộ từ quan sát gốc, giữ 13 trường người dùng và mã giá.
- `kiem-trang-thai-giao-dich-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: phần sau chuẩn bị đầu, 54 trường và 1.800 ô bảng; `mql5` cần `--build BUILD`. Hai hàm tìm mức/dữ liệu dịch vụ được cấp; chưa là toàn OnInit/EA.
- `kiem-trang-thai-giao-dich-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: phần sau chuẩn bị bot 3 `0x458e..0x574c`, 53 trường và 2.800 ô, gồm bảng chốt lời ảo; `mql5` cần `--build BUILD`. Hai thân tìm mức được thay bằng bộ ghi; chưa kiểm chia 0/cấp phát lỗi/toàn EA.
- `kiem-noi-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: nối phần trên tới trả về `0x5f34`, không đặt lại trạng thái tại điểm nối `0x574c`; 130 trường/2.800 ô. `mql5` cần `--build BUILD` và chạy trước `original`; hai thân tìm mức/ba thân bảng được thay bằng bộ ghi.
- `kiem-noi-chuan-bi-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: thêm thân chuẩn bị `0xe0c0` và giá mở ngày riêng, so 234 trường/dãy chỉ báo/2.800 ô từ `0x4580` tới trả về. `mql5` cần `--build BUILD`; `errors RUN --build BUILD` kiểm riêng hai ca thiếu dãy và một ca chia 0. Chưa chạy các thân tìm mức/bảng hoặc toàn EA.
- `kiem-noi-ngu-canh-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: thêm đoạn tạo ngữ cảnh `0x3ce6` vào luồng trên, giữ chung mã giá/mã nhận diện/bình luận/bảng; 248 trường/dãy chỉ báo/2.800 ô. `mql5` cần `--build BUILD` và chạy trước `original`; chưa ghép phần chọn tần suất phía trước hoặc toàn EA.
- `kiem-noi-chon-toan-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: chạy từ đổi giờ/chọn tần suất `0x3840` tới trả về, nguyên thân mùa hè/đổi tiền/chuẩn bị; 274 trường/dãy chỉ báo/2.800 ô. `mql5` cần `--build BUILD` và chạy trước `original` để đo phản hồi lịch/chuỗi/phép chia dư. Chưa ghép tài khoản/lịch tin phía trước hoặc toàn EA.
- `kiem-noi-von-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: từ khởi tạo vốn `0x1279` qua 900 ô lịch dự phòng tới trả về; 283 trường/2.800 ô bảng. `mql5` cần `--build BUILD`, dùng tài khoản/kho giá trị giả trong bộ kiểm; không sửa tài khoản hoặc kho MT5 thật. Chưa ghép phần lấy lịch tin trước đó hoặc toàn EA.
- `kiem-noi-tin-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: nối phần tin từ `0xd60` tới trả về; 284 trường/2.800 ô bảng/900 ô lịch, ba thân lịch được cấp kết quả. `mql5 RUN --build BUILD` chạy trước `original`.
- `kiem-noi-lich-that-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: chạy nguyên ba thân lịch trong luồng trên; mảng lịch/lỗi dịch vụ được cấp. Bộ ghi giữ lỗi cũ khi lời gọi không tạo lỗi mới. Chưa chạy ba thân bảng hoặc toàn EA.
- `kiem-noi-muc-gia-that-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: thêm nguyên hai thân tìm điểm vào và hai thân kiểm lệnh chờ gần giá vào luồng trên; giá/lệnh là dữ liệu kiểm. Không gửi lệnh thật hoặc chạy quyền dùng; `mql5` cần `--build BUILD` và chạy trước `original`.
- `kiem-noi-bang-that-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: thêm nguyên ba thân bảng và hai hàm ô bảng; so chữ/vị trí/màu/đối số/thứ tự dịch vụ, có 9 chiến lược và các chế độ riêng bot 3. `mql5` cần `--build BUILD`, chạy trước `original`; chưa so ảnh vẽ thật, quyền dùng hoặc toàn EA.
- `kiem-duoi-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: đuôi `0x4e77..0x5658`, 309 ca/74 trường, gồm chuỗi lệnh, lịch sử và thứ tự ba hàm bảng; `mql5` cần `--build BUILD`. Thân ba hàm bảng, dữ liệu dịch vụ và cấp phát thành công được cấp riêng; chưa là nhánh lỗi sau `0x5658`, toàn OnInit hoặc EA.
- `kiem-duoi-khoi-dong-bot-3.py generate | prepare|mql5|original|compare RUN`: đuôi bot 3 `0x574c..0x5f34`, 80 trường; chuỗi/lịch sử chạy thật, ba hàm bảng ghi đối số và thay đổi chung. `mql5` cần `--build BUILD` và chạy trước `original`; chưa ghép chuẩn bị/phần giữa hoặc thân bảng trong lượt này.
- `kiem-gio-mua-he-bot-2.py prepare|mql5|original|compare RUN`: so nguyên hàm đổi giờ mùa hè bot 2, dùng đúng bản chụp/EX5 đã cài; `mql5` cần `--build BUILD` và chạy trước `original`. Dùng MT5 thử riêng bot 1, kiểm cả đầu vào/thứ tự lời gọi và bộ nhớ chuỗi; chưa ghép toàn bot 2.
- `kiem-doi-tien-bot-2.py prepare|mql5|original|compare RUN`: chạy nguyên hai hàm đổi tiền và hàm chuỗi gốc; so kết quả/mã lỗi/thứ tự mọi lần đọc tiền tệ và tỷ giá. `mql5` cần `--build BUILD`; `errors ERROR_RUN --build BUILD` kiểm riêng 4 ca chia 0. Dùng máy thử riêng bot 1; chưa kiểm lỗi cấp phát/toàn EA.
- `kiem-noi-chuan-bi-danh-gia-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: so các giá trị nối với vùng gốc sau chuẩn bị; `mql5` cần `--build BUILD`, bản dựng bật kiểm chia 0.
- `kiem-giu-trang-thai-danh-gia-bot-1-3.py generate BOT | run BOT RUN --build BUILD`: kiểm giữ trạng thái sau hai lần gọi, lần sau trả sớm; thân đánh giá được thay bằng bộ ghi.
- `kiem-phu-dinh-noi-trang-thai-bot-1-3.py generate BOT | run BOT RUN --build BUILD`: chạy lại phép kiểm trên bản nối cũ; phải phát hiện sai.
- `kiem-cau-noi-danh-gia-bot-1-3.py`: kiểm lại mã băm nguồn/biên nhận/kết quả của ba bộ trên; chưa phải toàn EA.
- Đặc tả thứ tự khởi tạo nằm ở `danh-gia-doc-lap/initialization-flow-20261028-r1.md`; còn chờ đối chiếu nhánh quyền dùng và sự kiện EA trước khi viết OnInit bàn giao.
- `kiem-khoi-tao-von-bot-1-3.py`: lượt mới khớp 616/616 ca vốn/tài khoản cho mỗi bot; phạm vi chỉ là phần khởi tạo vốn độc lập.
- `BotNInitializationGate.mqh`: giữ cờ hoạt động/chế độ kiểm thử/cờ M1 theo đoạn OnInit đã chốt; không tự vượt kiểm quyền.
- Bằng chứng tĩnh nhánh kiểm quyền nằm ở `danh-gia-doc-lap/authorization-flow-20261028-r1.md`; không gửi mạng và không lưu khóa.
- `trich-dieu-kien-tai-khoan-bot-1.py NEW_RUN`: trích riêng 226 cặp chuỗi và ứng viên số từ C, ghi trong `.local/` và không in dữ liệu riêng. Danh sách số từ C chưa đủ, không dùng làm chuẩn bàn giao.
- `kiem-cay-tai-khoan-goc-bot-1.py NEW_RUN`: dùng Z3 theo lệnh máy để chứng minh cây số trên toàn miền 64 bit, rồi so mọi số cho phép và các biên với hàm gốc. Dãy số chỉ lưu `.local/`; kết quả đã chốt 1.075 giá trị và 5.000 phép đối chiếu. Chưa là toàn hàm quyền dùng.

- `kiem-lich-su-chien-luoc-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: toàn hàm lịch sử từng chiến lược và bộ lưu dùng chung, 270ca mỗi bot; `mql5` cần `--build BUILD`. Ba phép cộng chạy trên CPU thật sau đối chứng100cặp; các dịch vụ/dãy được đo trên MT5 riêng.
- `kiem-loi-lich-su-chien-luoc-bot-1-3.py generate BOT | run BOT RUN --build BUILD`: bốn nhánh lỗi dãy, so lời gọi/trạng thái ngay trước lỗi; MT5 cố ý dừng với mã4294967295, không gọi là thoát thường.

- `kiem-tao-bang-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: toàn hàm tạo bảng, 170/179 ca khớp; `mql5` cần `--build BUILD`, chạy trước `original`. Nguyên các thân tạo ô/chọn tin; chưa là toàn EA.
- `kiem-hinh-bang-bot-1-3.py generate BOT | run BOT RUN --build BUILD`: dựng bảng thật trên MT5 riêng, xuất đối tượng và ảnh; đã có45/50đối tượng,8/9hàng. Chưa so ảnh gốc.
- `phan-tich-tao-bang-bot-1-3.py BOT OUTPUT [--mode N] [--frequency N]`: đọc luồng tạo bảng gốc với phản hồi giả để phân tích; không dùng riêng kết quả này để xác nhận mã đã khớp.

- `kiem-vong-doi-day-du-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: kiểm mới62ca mỗi bot, cờ byte đúng1/đổi giữa dịch vụ/số chỉ báo32bit/mã lỗi. `mql5` cần `--build BUILD`. Công cụ cũ bốn ca được giữ cho bằng chứng lịch sử.
- `tao-khai-bao-cai-dat-bot-1-3.py [--check]`: sinh đủ72/80đầu vào và7menu từ dữ liệu đã đọc, gồm dòng phân cách.
- `kiem-gia-tri-cai-dat-bot-1-3.py run BOT RUN --build BUILD | compare BOT RUN`: nạp4/10bộ .set trong MT5riêng, so288/800giá trị; chưa so toàn hành viEA hoặc ảnh menu.
- `kiem-o-bang-hien-thi-bot-1-3.py generate BOT | prepare|mql5|original|compare BOT RUN`: nguyên hàm ô chữ,172ca mỗi bot và5.160lời gọi, có trạng thái đổi trong dịch vụ. `mql5` cần `--build BUILD`. Còn toàn bảng/ảnh/EA.

- `kiem-danh-gia-co-thong-ke-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  nối thân đánh giá đã kiểm với thống kê cuối và dọn bảng theo giờ; bot1
  61/61 ca, bot3 57/57 ca. `mql5` cần `--build BUILD`; khởi tạo/thoát, menu
  và toàn EA vẫn nằm ngoài phạm vi.
- `tao-bo-kiem-danh-gia-co-thong-ke.py`: tạo hai bộ kiểm có cùng trạng thái
  từ đầu đánh giá tới phần hiển thị cuối.

- `kiem-danh-gia-lien-tuc-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  từ đầu đánh giá qua phiên/giá/dừng-chốt/quản lý tới hết tạo lệnh;
  61/61caB1,57/57caB3; mọi thân con thật, trạng thái chung. `mql5` cần
  `--build BUILD`. Còn thống kê/hiển thị cuối hàm, khởi tạo và toànEA.
- `tao-bo-kiem-danh-gia-lien-tuc.py`: tạo hai bộ ghi đoạn ghép; có báo
  phiên, ArrayResize đo trên MT5, đủ trạng thái mảng và thông báo có kiểu.
- `kiem-quan-ly-trang-thai-chung.py generate|prepare|mql5|original|compare BOT RUN`:
  quản lý nhận trực tiếp7nhóm trạng thái và11thiết lập ngoài; cố ý đặt sai
  ô cũ để bắt đọc nhầm.352/352caB1,364/364caB3, chạy nguyên thân bảng và
  giao dịch. `generate BOT` tạo nguồn, `mql5` cần `--build BUILD`; dùng
  MT5 riêng mỗi bot. Chưa gồm bộ điều phối quản lý/toàn phần đánh giá/EA.

- `kiem-luong-sau-quan-ly-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  nối nguyên thân bảng→vốn→khối lượng→chỉnh lệnh chờ→điều kiện dừng→tin→
  tạo lệnh,296/296caB1,392/392caB3; có5chế độ khối lượng mỗi bot.
  `mql5` cần `--build BUILD`. Tắt rút tiền, chưa gồm phần trước quản lý,
  thống kê/lifecycle/ảnh bảng và toànEA. Không đặt lại dữ liệu giữa các khối.
- `tao-bo-kiem-luong-sau-quan-ly.py`: tạo hai bộ ghi ghép và nguồn kiểm
  biên dịch gọi dịch vụ thật, giữ cùng đối tượng/biến đã nối vị trí gốc.

- `kiem-bang-thong-tin-mo-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  so toàn hàm cập nhật chữ/lãi lỗ mở `e1b0`/`14fa0`, gồm quét nhóm mã,
  tin sắp tới, mọi chế độ và trạng thái đọc lại sau dịch vụ. `mql5` cần
  `--build BUILD`; chạy trước `original` để đo cách đổi số/ngày thành chữ
  trong MT5. Đã khớp297/297caB1,324/324caB3; chưa kiểm ảnh hoặc toànEA.
- `kiem-vong-doi-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  kiểm hàm dọn khi thoát của cả hai bot; 4/4 ca mỗi bot, gồm nhánh 300,
  giải phóng chỉ báo và `ObjectsDeleteAll`. `mql5` cần `--build BUILD`;
  khởi tạo và toàn EA vẫn nằm ngoài phạm vi.

- `kiem-bang-thong-tin-lich-su-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  so toàn thân thống kê lịch sử và chữ lãi/lỗ cuối hàm; bot1 222/222 ca,
  bot3 243/243 ca. `mql5` cần `--build BUILD`; không kiểm ảnh biểu đồ hay
  toàn EA.
- `tao-bo-kiem-bang-thong-tin-lich-su-bot-1-3.py`: tạo bộ ghi hai bot,
  giữ đúng số lần đọc vé/lãi/phí/hoán đổi và trạng thái bảng.

- `tao-bo-kiem-bang-thong-tin-mo-bot-1-3.py`: tạo hai bộ ghi MT5 riêng
  và hai nguồn kiểm biên dịch gọi dịch vụ thật; không gửi lệnh giao dịch.

- `kiem-vong-phat-sinh-lenh-bot-3.py prepare|mql5|original|compare 3 RUN`:
  toàn vòng26f9e..29c88,260ca/23.556dịchvụ, nguyên thân con; `mql5`
  cần `--build BUILD`. Có cổng giới hạn vị thế/nhóm15mã/giá riêngB3.
- `tao-bo-kiem-vong-phat-sinh-lenh-bot-3.py`: tạo bộ ghi vòngB3.
- `kiem-luong-danh-gia-giao-dich.py prepare|mql5|original|compare BOT RUN`:
  nối liên tục NFP→hết vòng tạo lệnh;175caB1/267caB3; `mql5` cần
  `--build BUILD`; volume0/rúttiềntắt. Chưa gồm phần đầu đánh giá/UI/EA.
- `tao-bo-kiem-luong-danh-gia-giao-dich.py`: ghép bộ ghi, giữ đối tượng/
  mảng/trạng thái chung. `danh-gia-doc-lap/continuous-trade-flow-20261027-r1/audit-decisions.py BOT RUN`
  đo RIP/decision thực tế của ca kiểm soát, từ chối fixture không tới nhánh.

- `kiem-vong-phat-sinh-lenh-bot-1.py prepare|mql5|original|compare 1 RUN`:
  cả vòng vào lệnh1ca24..1e94f, nguyên các thân con;168ca/14.103dịchvụ.
  `mql5` cần `--build BUILD`. Bộ ghép dùngvolume0/rúttiềntắt, còn trước/
  sau vàtoànEA. So đúng trạng thái dùng/ghi, không xem padding cache là
  biến độc lập với scalaractive_step ở0x673e8.
- `tao-bo-kiem-vong-phat-sinh-lenh-bot-1.py`: tạo bộ ghi AccountInfo,
  ký quỹ và toàn bộ trạng thái vòng/giao dịch; không dùngtài khoảnthật.

- `kiem-cap-nhat-muc-gia-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  ghép tới cổng vào/timestamp/mức trên-dưới;1.128ca mỗi bot. `mql5`
  cần `--build BUILD`. Chỉ số caller/timestamp khác chỉ số giá sống;
  Sourcehelper nhận tham chiếu và giữ đọc lại sau dịch vụ. Còn phát
  sinh lệnh/thống kê cùng nến/toànEA. Bộ đọc tránh chép lặp băng lớn.
- `tao-bo-kiem-cap-nhat-muc-gia.py`: tạo bộ ghi iTime/iHigh/iLow cùng
  trạng thái/bảng; ghi đối số trước tác động dịch vụ, không thay luật bot.

- `kiem-gioi-han-lenh-cho-day-du.py prepare|mql5|original|compare BOT RUN`:
  ghép tin/cuối tuần/chênh lệch/đặt lại tới giới hạn lệnh,989ca mỗi bot.
  `mql5` cần `--build BUILD`; so tổng thay giữa các vòng/cờ/giới hạn sống,
  count→delete mua→count→delete bán. Chưa qua cổng vào/toànEA.
- `tao-bo-kiem-gioi-han-lenh-cho.py`: tạo bộ ghi hai bot, cấp tám trả lời
  tổng mỗi ca để kiểm đọc lại; không thay thuật toán trong nguồn bot.

- `kiem-khoi-phuc-lenh-da-luu-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  ghép tin/cuối tuần/lưu-hủy/đặt lại lệnh tới trước giới hạn. `mql5`
  cần `--build BUILD`;801ca mỗi bot. Thử lại/thông báo/mã lỗi/đổi chữ
  đều được đối chiếu; lỗi dịch vụ và chờ được cấp ở rìa, chưa toànEA.
- `tao-bo-kiem-khoi-phuc-lenh-da-luu.py`: tạo bộ ghi/caller trực tiếp;
  kiểm bảo toàn lỗi khi đổi kiểu và ghi đầy đủ500ô bảng/trạng thái.

- `kiem-chenh-gia-cao-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  so liên tục tin→cuối tuần→lưu/hủy khi chênh lệch cao;640ca mỗi bot,
  đủ500ô bảng. `mql5` cần `--build BUILD`. Đổi số thành chuỗi được đo
  riêng trong MT5; thân lưu/hủy/gửi gốc tự chạy. Chưa có nhánh đặt lại/EA.
- `tao-bo-kiem-chenh-gia-cao.py`: tạo hai Script/bộ gọi trực tiếp,
  mở rộng bộ ghi cuối tuần; không thay luật bot.

- `kiem-tin-va-cuoi-tuan-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  so liên tục tin→đóng cuối tuần, giữ nguyên các thân đóng/hủy/gửi.
  `mql5` cần `--build BUILD`; r2:406ca mỗi bot, gồm thay trạng thái
  tại rìa dịch vụ để kiểm thứ tự. Chỉ phần tin/cuối tuần, chưa toànEA.
- `tao-bo-kiem-tin-va-cuoi-tuan.py`: mở rộng bộ ghi phần tin cho
  cấu hình/cờ cuối tuần và tác động của dịch vụ; tạo hai Script.

- `kiem-chuoi-tin-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  chạy liên tục NFP→lãi suất→CPI→chọn lịch, không đặt lại trạng thái.
  MQL5 ghi trả lời dịch vụ; mã máy gốc phải khớp trạng thái trước từng
  lần gọi, đối số và kết quả cuối. `mql5` cần `--build BUILD`.
  Lượt r7:133ca/10.243dịch vụ mỗi bot. Chỉ phần tin, chưa là toànEA.
- `tao-bo-kiem-chuoi-tin.py`: tạo Script kiểm từ bộ ghi NFP hiện có,
  thêm lịch USD/US và trạng thái lãi suất/CPI/chọn lịch; không sửa luật bot.

- `kiem-lich-ir-cpi-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  helper lãi suất/CPI,490ca thường +16ca lỗi mỗi bot, so truy vấn,
  điều kiện chọn, mốc trả/mã lỗi/thông báo và mảng xuôi-ngược.
  `mql5`/`errors` cần `--build BUILD`; lỗi terminal được cấp ở rìaSDK,
  StringFindvà mã lỗi của nó được đo thật trong MT5. Chưa là caller/EA.

- `kiem-nfp-toan-nhanh-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  nguyên nhánhNFPvà các thân lịch/giờ/hủy/đóng/gửi. Chạy mql5 trước
  original để đo trả lời đổi số/ngày/chuỗi/toán học của MT5; kiểm gốc
  phải yêu cầu đúng đầu vào/thứ tự và trạng thái trước mỗi dịch vụ.
  `mql5` cần `--build BUILD`. Lượt b1/b3-nfp-filter-20261027-r2:
  107ca,3.723dịch vụ,42gửi/17đóng mỗi bot; chưa là toàn evaluator/EA.
- `tao-bo-kiem-nfp-toan-nhanh.py`: tạo hai Script ghi dịch vụ từ cùng
  bộ trường/35trường giao dịch đã kiểm; không thay thuật toán trong source bot.

- `kiem-chon-tin-day-du-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  selector đầy đủ qua helperchuỗi gốc, so nhãn/thời điểm/trạng thái và
  thứ tự giờ máy chủ;961ca mỗi bot, gồm946ca phần số học sửa tràn32bit.
  `mql5` cần `--build BUILD`; chưa phải toàn nhánh lịch/hủy/đóng hoặcEA.
- `danh-gia-doc-lap/news-selector-20261027-r1/probe-nfp-manual-string.py BOT OUTPUT_JSON`:
  đọc nguyên đoạn ghép chuỗi NFPdựphòng, dừng trướcStringToTime; khung/
  lịch đã lưu và trả lời dịch vụ được cấp, không gọi đó là kiểm toànnhánh.

- `kiem-huy-lenh-theo-khoang-cach.py prepare|original|mql5|compare BOT RUN`:
  quét mua/bán qua nguyên thân hủy/gửi, giữ giá tham chiếu trước đọc giá
  lệnh và khoảng cách sau đọc. `mql5` cần `--build BUILD`;698ca mỗi bot,
  không phải toàn nhánh NFP/EA. Bộ so so từng byte toàn kết quả; khi lệch
  báo vị trí byte đầu, không xem các ca chưa tách được là đã đạt.
- `tao-bo-kiem-huy-theo-khoang-cach.py`: tạo bộ kiểm/nguồn gọi trực tiếp
  từ phần trả lời dịch vụ đã kiểm; không sửa các bộ kiểm cũ.

- `kiem-lich-nfp-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  chạy nguyên helper tìm lịch NFP, so thời điểm/mã lỗi/dịch vụ. `mql5`
  và `errors` cần `--build BUILD`; cờ xuôi/ngược hai mảng đều được cấp.
  Lượt b1/b3-nfp-calendar-20261027-r2:1.916ca thường +8ca lỗi mỗi bot;
  dữ liệu lịch/cấp phát được cấp, chưa nối nhánh hủy/đóng hoặc toànEA.

- `kiem-chuoi-doi-khoi-luong-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  chuỗi cổng vốn→toàn khối lượng/rút tiền/đổi tiền→xóa/mở/gửi lệnh chờ,
  giữ chung bộ nhớ/chỉ số/mảng. `mql5`/`errors` cần `--build BUILD`;
  chạy mql5 trước original để đo chuỗi số MT5. Lượt b1/b3-resize-flow-20261027-r1:
  316ca thường +2ca lỗi mỗi bot; không phải toàn evaluator/EA.
- `tao-bo-kiem-chuoi-doi-khoi-luong.py`: tạo bộ kiểm ghép từ các bộ trả
  lời dịch vụ đã kiểm của volume/resize; giữ nguyên các tệp kiểm cũ,
  không thêm quy tắc trong nguồn bot. Cần biên dịch lại sau khi tạo.

- `kiem-khoi-luong-thuc-bot-1-3.py prepare|mql5|original|compare BOT RUN`:
  toàn thân khối lượng/rút tiền/đổi tiền; chạy mql5 trước để đo chuỗi số
  của MT5 thật. `mql5` và `errors` cần `--build BUILD` đúng bộ kiểm đã
  biên dịch bật kiểm chia0. `errors` chạy từng ca lỗi riêng, so nhật ký
  mới và từng byte dịch vụ/trạng thái trước lỗi. Lượt chốt b1/b3-volume-runtime-20261027-r3:
  1.003/1.039ca thường và5/6ca lỗi; chưa ghépEA, chưa đủ trạng thái sát lỗi.

# Công cụ hiện hành cho bot 1 và 3

Chạy từ gốc dự án. Mỗi lượt dùng tên mới, giữ nguyên bằng chứng cũ.

| Công cụ | Đầu vào và kết quả | Giới hạn |
|---|---|---|
| `xem-quan-ly-goc.py` | Bot, cặp vị trí đầu/cuối viết hệ16; thêm `--full-snapshot` để đọc hàm khác trong bản chụp; in lệnh và vị trí dữ liệu, mã kiểm của hàm | Mặc định đọc hai thân quản lý trong analysis.json; cuối khoảng không được tính; không sửa EX5 hoặc chạy MT5 |
| `thu-ket-qua-claude.py` | Tên đợt và `--runs` các tên việc; lưu biên nhận, câu giao/đáp và mã kiểm tra | Kiểm model/mức suy nghĩ từ yêu cầu thật trong nhật ký; đã giao tệp chưa đồng nghĩa mã đạt; Ultracode vẫn cần bằng chứng riêng |
| `giao-claude-phan-viec.ps1` | `-Prompt`, `-Run`, `-OutputDirectory`; khởi chạy Claude ghi đề xuất trong thư mục riêng | Chỉ giao phần đã đủ mô tả; không tự ghép nguồn, không giao lại phần bị từ chối dưới tên khác |
| `kiem-ban-git-quan-ly.py` | `--manifest FILE --case-run BOT:RUN --compile-only BOT:BUILD`, thêm `--ref HEAD` sau commit; so nguồn/phụ thuộc đúng byte Git, kết quả, bản dựng và EX5 gốc | Chỉ đọc; kiểm đúng phạm vi các lượt được chọn, không xác nhận EA đầy đủ |
| `bien-dich.ps1` | `-Bot`, `-Terminal` riêng, `-Run`, `-Source` đường dẫn đầy đủ của nguồn; tạo biên nhận và giữ bản dựng | Biên dịch thành công chỉ chứng minh mã được chấp nhận, chưa chứng minh hành vi |

Ví dụ đọc hai đoạn, không sửa tệp:

```powershell
python -I -B -X utf8 dich-nguoc/khoi-phuc/cong-cu/xem-quan-ly-goc.py 1 27ee4 28220 2b8ed 2bc82
python -I -B -X utf8 dich-nguoc/khoi-phuc/cong-cu/xem-quan-ly-goc.py 3 e0c0 e150 --full-snapshot
```

Khoảng sai báo lỗi trước khi đọc; chỉ chấp nhận bot1/3. Các phép kiểm
riêng của từng phần ở `bot-cua-toi-1/tests/` và `bot-cua-toi-3/tests/`.

Phép kiểm ghép mới:

- `kiem-cong-doi-von-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  973ca cổng vốn trước tính khối lượng/tạo lại lệnh; so nhánh chọn và
  mốc lưu (bot1 ghi khi chọn,bot3 giữ). Mql5 cần `--build BUILD` của
  `BotNPendingResizeBalanceCheck.mq5`, dựng với kiểm chia0. Chạy thêm
  `errors BOT RUN --build BUILD` để so6ca dừng chia0/nhật ký/trạng thái.
  Phần native không gọi SDK/hàm con, chưa là phép ghép khối lượng/EA.

- `bot-cua-toi-1/tests/check-evaluation-pending-resize.py prepare|mql5|original|compare RUN`:
  278ca vòng1a817..1b317 sau tính khối lượng; thân xóa34150/mở32dd0/gửi950
  chạy nguyên. Khácbot3 ở hàm xóa trảvoid, địa chỉ dữ liệu và8ô khối lượng.
  Dùng chung bộ đầu vào, mã gốc bot1 tự cho kết quả; mql5 cần
  `--build BUILD` của `Bot1EvaluationPendingResizeCheck.mq5`. Đầu vào/
  dịch vụ/cấp chuỗi được cấp, chưa có cổng trước đó hoặc EA.

- `bot-cua-toi-3/tests/check-evaluation-pending-resize.py prepare|mql5|original|compare RUN`:
  278ca vòng22a59..235f7 sau tính khối lượng; nguyên thân xóa32450,
  mở3e580 và gửi950, đủ200ô bảng/35trường/4chuỗi cùng thứ tự dịch vụ.
  Mql5 chạy trước với `--build BUILD` của `Bot3EvaluationPendingResizeCheck.mq5`
  để đo chuỗi chuyển số; native kiểm lại giá trị/kiểu đầu vào. Không chạy
  cổng/quản lý phía trước, đầu vào/trả lời dịch vụ/cấp chuỗi được cấp;
  chưa là EA. `inspect-results.py RUN` trong phân tích `pending-resize-20261027-r1`
  đọc lại cấu trúc từng ca và chỉ nhãn trường lệch, không sửa bằng chứng.

- `bot-cua-toi-1/tests/check-first-zero-caller-context.py prepare|original|mql5|compare RUN`:
  3.628ca chạy nguyên evaluator tới nhánh vé đầu0 ở quản lý27368; so
  hàm thuần chốt byte R12B của cạnh nến mới,0..10phiên,16vị trí ngăn xếp,
  cờ/tổng vị thế/byte vào khác nhau. Mql5 cần `--build BUILD` của
  `Bot1ManagementCallerContextCheck.mq5`. Đầu vào cấp tại entry, không
  reset giữa đường, không sửa cờ bản quyền. Chưa là mọi nơi gọi/manager/EA.

- `bot-cua-toi-3/tests/check-evaluation-pending-cleanup.py prepare|original|mql5|compare RUN`:
  339 ca nguyên evaluator từ20ef0 qua phần đầu, dọn lệnh chờ và bổ sung
  dừng/chốt tới227c0. Các thân xóa32450/sửa32a90/gửi950 đều chạy thật;
  so đủ200ô bảng, trạng thái35trường/4chuỗi và toàn bộ đối số dịch vụ.
  Bước mql5 cần `--build BUILD` của `Bot3EvaluationPendingCleanupCheck.mq5`
  trong MT5 riêng. Câu trả lời SDK/cấp chuỗi được cấp, thông báo gửi log0;
  chưa là quản lý tiếp theo hoặc EA. `inspect-results.py RUN` cùng thư mục
  phân tích `evaluation-order-cleanup-20261027-r1` đọc lại đủ từng ca để chỉ chỗ lệch.

- `kiem-bo-sung-muc-dung-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  1.172 ca mỗi bot chạy liên tục từ đầu đánh giá qua quét bổ sung dừng/chốt,
  chạy nguyên thân sửa26d20/32a90 và gửi950; so theo byte đủ trạng thái35trường,
  chuỗi/NULL và dịch vụ. Bước mql5 dùng `--build BUILD` của
  `BotNEvaluationStopsCheck.mq5` trong MT5 riêng. Bot3 dùng cờ người gọi0,
  thông báo gửi bằng0; dịch vụ/cấp chuỗi thành công được cấp, chưa là EA.
  `danh-gia-doc-lap/evaluation-stops-20261027-r1/inspect-results.py BOT RUN`
  đọc lại từng ca/nhãn trường để chỉ chỗ lệch, không sửa bằng chứng.

- `bot-cua-toi-1/tests/check-evaluation-prelude.py prepare|original|mql5|compare RUN`:
  1.594 ca đầu đánh giá `18aa0..18eb1`, gồm cả các nhánh báo/kiểm phiên;
  so30giá trị và đầy đủ thứ tự, đối số, chuỗi dịch vụ. Dùng chung dữ liệu
  đầu vào với bộ bot3, nhưng chạy mã gốc bot1 riêng; trường DL trong dữ
  liệu được bỏ, không thêm cờ người gọi vào hàm bot1. Bước mql5 dùng
  `--build BUILD` của `Bot1EvaluationPreludeCheck.mq5` trong MT5 riêng.
  Dữ liệu dịch vụ/cấp bộ nhớ thành công được cấp; chưa so ngữ cảnh nối
  sang quản lý vị thế, các nhánh sau hoặc toàn EA.

- `bot-cua-toi-3/tests/check-evaluation-prelude.py prepare|original|mql5|compare RUN`:
  1.594 ca chạy từ entry `20ef0` qua báo/kiểm giờ giao dịch tới `212ff`,
  gồm cập nhật giá/lịch. So 31 giá trị và toàn bộ thứ tự, đối số, chuỗi
  thông báo/dịch vụ. Bước mql5 dùng `--build BUILD` của
  `Bot3EvaluationPreludeCheck.mq5` trong MT5 riêng. Giờ, lịch, phiên,
  chuỗi giờ, giá và cấp bộ nhớ thành công được cấp; không chạy phần
  quét lệnh/vị thế, EA hoàn chỉnh hoặc lỗi cấp bộ nhớ.

- `bot-cua-toi-3/tests/check-evaluation-head.py prepare|original|mql5|compare RUN`:
  432 ca đầu đánh giá `20ef0..211ea/216e5`; so 17 giá trị, chuỗi UTF-16 và NULL.
  Bước mql5 dùng `--build BUILD` của `Bot3EvaluationHeadCheck.mq5` trong MT5
  riêng. Ngày giờ/thông tin MQL, calendar ban đầu và cấp chuỗi thành công
  được cấp; chưa chạy các nhánh sau hoặc toàn EA.

- `kiem-nap-chien-luoc-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  chạy liên tục khối nạp cấu hình → ghi chú/mã/đổi tiền → lời gọi chuẩn bị
  thật của hàm điều phối. Bot 1 so 432 ca/127 giá trị; bot 3 so 2.106 ca/132
  giá trị, thêm chuỗi UTF-16 đầy đủ. Kiểm địa chỉ quay về, chỉ số, một lần
  gọi chuẩn bị và thứ tự dịch vụ xuyên cả luồng. Bước mql5 cần `--build BUILD`,
  dựng `BotNStrategySetupCheck.mq5` với `-CheckFloatingPointDividers` trong
  MT5 riêng. Các hằng thanh ghi trước điểm đầu, ngăn xếp và dịch vụ được cấp;
  không đặt lại ở giữa; chưa chạy đánh giá hoặc toàn bộ EA.

- `kiem-ngu-canh-chien-luoc-bot-1-3.py prepare|original|mql5|compare BOT RUN`:
  so đoạn ghi chú/mã nhận diện/đổi tiền, 760 ca bot 1 và 1.818 ca bot 3.
  Ở bước mql5 thêm `--build BUILD`; phải dựng `BotNStrategyContextCheck.mq5`
  trong MT5 riêng với `-CheckFloatingPointDividers`. So toàn bộ chuỗi UTF-16,
  số tiền, Reference, số lần/thứ tự đọc tiền tài khoản và giá. Cấp phát thành
  công, thanh ghi đầu đoạn và dịch vụ được cung cấp; chưa phải toàn EA.
- `kiem-loi-ngu-canh-chien-luoc-bot-1-3.py BOT RUN --build BUILD`: chạy riêng
  2/3 ca chia 0; kiểm lớp lỗi và không ghi kết quả thường. Bot 3 có lỗi tại
  lần đổi tiền thứ hai. Chưa so đủ trạng thái trước lỗi.

- `bot-cua-toi-{1,3}/tests/check-profile-preparation.py`: prepare/original/mql5/compare,
  chạy thân nạp cấu hình rồi chuẩn bị trong cùng bộ nhớ native. Bot 1 so 432 ca/
  119 giá trị; bot 3 so 2.106 ca/124 giá trị. Dữ liệu tên mã, comment, vốn và
  dịch vụ được cấp; chưa phải dispatcher hay EA đầy đủ.

- `bot-cua-toi-3/tests/check-pending-submission.py`: prepare/original/mql5/compare,
  so332ca từ giá cơ sở đến đặt/thử lại/ghi bảng; các hàm con được cấp trả lời,
  giữ làm tròn thật; dùng `--build` ở mql5. Chưa là toàn chương trình chính.
- `bot-cua-toi-1/tests/check-management-router.py`: prepare/original/mql5/compare;
  --first-zero-ticket-changed chọn ngữ cảnh của bộ kiểm; hai manager được cấp trả lời.
- `bot-cua-toi-1/tests/check-position-management-flow.py`: --trade-children chạy thân
  hàm con; --first-zero-ticket-changed chọn ngữ cảnh riêng, --router-caller chạy
  nơi gọi theo lần nhận giá qua các thân quản lý thật. Chưa là EA.
- `bot-cua-toi-3/tests/check-preparation-full.py`: prepare/original/mql5/compare,
  dùng1.016ca thường và76giá trị, không nuốt18ca lỗi vào kết quả thường.
- `bot-cua-toi-3/tests/check-preparation-errors.py RUN --build BUILD`:18ca chia0,
  kiểm lớp lỗi và không có kết quả thường, chưa so mọi trạng thái trước lỗi.
- `bot-cua-toi-3/tests/check-runtime-profile.py`: prepare/original/mql5/compare,
  2.106 ca nạp 9 cấu hình, hạt giống và điều chỉnh; so toàn bộ 33 giá trị
  theo từng bit và kiểm trường ngoài phạm vi. Chỉ là khối trước EA, chưa là toàn bot.
- `bot-cua-toi-1/tests/check-runtime-profile.py`: prepare/original/mql5/compare,
  432 ca nạp 8 cấu hình, hai HL, hạt giống, NaN/vô cực và bốn ô điều chỉnh; so từng bit.
- `bot-cua-toi-1/tests/check-preparation-full.py`: prepare/original/mql5/compare,
  1.060 ca/87 giá trị từ thân chuẩn bị đầy đủ; gồm lỗi dịch vụ, mảng mẫu khác nhau,
  NaN/vô cực và thứ tự gọi. `--build` chọn bản Script đã biên dịch.
- `bot-cua-toi-1/tests/check-preparation-errors.py RUN --build BUILD`: 10 ca chia 0,
  hai ca mảng ngắn; so loại lỗi và không ghi kết quả bình thường, chưa so đủ
  trạng thái trước lỗi. Dùng MT5 riêng và dự án bật kiểm chia 0.
- `bot-cua-toi-3/tests/probe-division-behavior.py RUN --build BUILD`: đo6ca chia
  trong MT5riêng. `bien-dich.ps1 -CheckFloatingPointDividers` tạo dự án bật
  fpzerocheck1 và giữSHA; chỉ dùng khi bằng chứng gốc yêu cầu cách dừng này.
- `chay-chup-bot-1-3.py`/`chup-bot-1-3.py`/`tao-ho-so-ma-chup.py` nhận thêmbot2;
  giữ kiểmPID/đườngdẫn/mãbăm, bản gốc đãcàiSHA390d8..., không sửaEX5/khóa.
- `xuat-ma-co-du-lieu.ps1 -Bot N -Metadata ... -Ghidra ... -Java ... -Run ...`
  xuất C từ bản chụp/metadata đã kiểm; giữ lỗi từng hàm, không xem C làMQL5.
  Thư mục dự án Ghidra không được chứa thành phần bắt đầu dấu chấm.

- `BotNAllHeadersAPICompile.mq5`: biên dịch toàn bộ tệp tiêu đề của bot N
  trong một đơn vị dịch; bot1 84 tệp và bot3 91 tệp đều 0 lỗi/0 cảnh báo.
  Đây là kiểm ghép mã, chưa phải kiểm chạy EA.
- `kiem-noi-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: so liên tục `0x3cab..0x5658`, giữ chung mảng khối lượng/chỉ số/giờ/vé lệnh; `mql5` cần `--build BUILD`. Hai hàm tìm mức và ba hàm bảng được ghi nhận đối số, dữ liệu MT5 được cấp; chưa là toàn OnInit/EA.
- `kiem-noi-chuan-bi-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: mở rộng bộ trên, chạy nguyên thân chuẩn bị từ nơi gọi `0x3c9d` đến trả về; `mql5` cần `--build BUILD`. `errors RUN --build BUILD` so ba ca dừng lỗi mảng/chia 0. Giữ chung trạng thái, không dùng kết quả tự tính làm chuẩn.
- `kiem-noi-ngu-canh-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: nối thêm ngữ cảnh từ `0x3827`, dùng chung mã giá/mã chiến lược/bình luận qua chuẩn bị và cuối khởi động; `mql5` cần `--build BUILD`. Điều kiện từ phần tài khoản được cấp; chưa là toàn OnInit/EA.
- `kiem-noi-von-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: nối từ phần vốn `0x126c`, nạp 900 ô lịch rồi chạy đến trả về; `mql5` cần `--build BUILD`. So trạng thái giữa dịch vụ, chuỗi tên lưu và thông báo; tài khoản/lưu trữ được cấp dữ liệu thử. Chưa là toàn OnInit/EA.
- `kiem-noi-tin-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: nối phần tin từ `0xd60` qua vốn/lịch dự phòng/ngữ cảnh/chuẩn bị đến trả về. `mql5` cần `--build BUILD`; ba thân lấy lịch được cấp kết quả, bộ chọn tin gốc chạy thật; chưa gồm cổng quyền dùng hoặc toàn EA.
- `kiem-noi-lich-that-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy cả ba thân lấy lịch trong luồng khởi động đã nối. `mql5` cần `--build BUILD`; dịch vụ cấp các mảng sự kiện/giá trị, chiều mảng và mã lỗi. Có kiểm lỗi mới thay lỗi cũ giữa các lịch; chưa gồm cổng quyền dùng hoặc toàn EA.
- `kiem-noi-muc-gia-that-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy thêm hai thân tìm mức và kiểm lệnh gần trong luồng khởi động có lịch thật. `mql5` cần `--build BUILD`; chỉ dịch vụ giá/lệnh được cấp phản hồi, không cấp kết quả mức giá. Chưa gồm ba hàm bảng/cổng quyền dùng/toàn EA.
- `kiem-noi-bang-that-khoi-dong-bot-1.py generate | prepare|mql5|original|compare RUN`: chạy cả ba thân hàm bảng trong luồng sau cổng quyền. `mql5` cần `--build BUILD`; so lời gọi/chuỗi/trạng thái, chưa so ảnh vẽ thật. Bộ chạy dừng nếu chạm các hàm quyền; không cấp dữ liệu giả để thực thi phần bảo vệ.
- `kiem-phu-dinh-noi-khoi-dong-bot-1.py generate | run RUN --build BUILD --source-run SOURCE_RUN --fault control|reset-lots|reset-index|old-start-lots|reset-ticket|wrong-comment`: kiểm bản MQL5 cố ý nối sai. `control` phải khớp toàn bộ; năm lỗi còn lại phải bị phát hiện. Không ghi đè lượt cũ, không sửa nguồn phục hồi.
