# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Đêm chập tối trên đoạn đường đô thị rộng của Town03, mặt đường có bóng ướt nhẹ nhưng không thấy hạt mưa hay sương mù (chưa đạt mưa 42, sương 12 của S-01). Xe buýt Mitsubishi Fuso Rosa chắn ngang gần hết mặt đường và `person #3` đi bộ ngay phía trước thân xe; không thấy xe con phía trước hay các xe chạy tự do dù S-01 yêu cầu tối đa 40 xe và 20 người.
- Nhận xét nhãn: Box và mask của `bus #1` (579×242, vis=0.99) và `person #3` (42×128, vis=1.00) rất sát đối tượng, không sót vật nào trong khung hình. Tuy nhiên người đi bộ lộ 100% hoàn toàn trước thân xe buýt nên không tạo ra tình huống che khuất như mục tiêu kịch bản; 14 đối tượng khác trong JSON đều bị che khuất hoàn toàn (vis=0).
- Cần cải thiện kịch bản: Đổi góc đặt xe buýt từ ngang vuông góc sang đỗ sát lề hoặc chéo 15–30°, đồng thời đặt thêm người đi bộ ló dần từ sau đầu/đuôi xe buýt (vis 0.3–0.7) và tăng mật độ xe lưu thông xung quanh; bật hiệu ứng hạt mưa rơi rõ hơn và thêm sương mù.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đoạn đường sát bức tường chắn bê tông bên phải và dải phân cách có cây bên trái; lỗi đặt vật thể nghiêm trọng khi thân cây và tán lá đâm xuyên qua đuôi xe buýt, còn đầu xe gần như đâm thẳng vào tường chắn. Mặt đường chỉ hơi bóng, không thấy mưa rơi hay sương mù, và chỉ có 1 xe buýt + 1 người đi bộ (thiếu xe con và dòng xe nền của S-01).
- Nhận xét nhãn: Mask của `bus #1` (659×271, vis=0.94) bị tán lá và thân cây khoét lỗ đúng với phần nhìn thấy, box vẫn bao trọn chiều dài xe; `person #3` (48×145, vis=1.00) sát thân người ở gần bánh trước xe buýt. Nên loại bỏ frame này khỏi tập huấn luyện vì lỗi xuyên vật thể (clipping) quá nặng dù nhãn chính xác.
- Cần cải thiện kịch bản: Thêm kiểm tra va chạm (collision check) và giữ khoảng cách tối thiểu với vỉa hè, cây xanh, tường chắn trước khi spawn xe buýt; chỉ đặt xe buýt trong phạm vi lòng đường hợp lệ.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng có cột đèn đường và đèn giao thông đỏ ở nền sau; xe buýt đỗ chắn ngang tim đường với vạch vàng đôi, `person #3` đứng giữa thân xe đi sang phải. Ánh sáng đèn đường khá đều, mặt đường chỉ hơi ẩm chứ không thấy mưa rơi, và toàn bộ ngã tư trống trơn không có xe nào khác (sai lệch lớn so với mật độ 40 xe / 20 người của S-01).
- Nhận xét nhãn: `bus #1` (569×240, vis=0.99) và `person #3` (40×120, vis=1.00) có mask và bounding box chính xác, sát viền kể cả gương chiếu hậu bên phải của xe buýt. Không có vật thể nào bị bỏ sót hoặc visibility thấp cần lọc.
- Cần cải thiện kịch bản: Bổ sung xe cộ đi qua ngã tư và dừng chờ đèn đỏ, thay đổi mẫu người đi bộ (trang phục, độ tuổi, tư thế) thay vì lặp lại cùng một model `person #3`, đồng thời tăng cường hiệu ứng mưa và vũng nước phản chiếu đèn giao thông.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Lặp lại đoạn đường có tường chắn bê tông bên phải giống ảnh 02, đuôi xe buýt trèo lên dải phân cách ngay sát gốc cây bên trái. Điểm cộng là có thêm một xe con (`car #16`) xuất hiện ở làn đường rẽ bên phải với đèn chiếu sáng, nhưng mưa và sương mù vẫn gần như không thấy rõ.
- Nhận xét nhãn: `bus #1` (533×230, vis=0.93, bị nhánh cây góc trên trái che nhẹ), `person #3` (44×123, vis=1.00) và `car #16` (129×39, vis=1.00) đều có box và mask sát vật. Dù `car #16` có chiều cao 39 px hơi dẹt, xe rất rõ nét và đầy đủ hình dáng nên cần giữ lại nhãn này.
- Cần cải thiện kịch bản: Đa dạng hóa vị trí spawn trên bản đồ để tránh lặp lại cùng một đoạn tường chắn, tránh đặt đuôi xe buýt đè lên vỉa hè/cây, và cho xe con di chuyển gần hơn hoặc bị che một phần để tăng độ khó cho mô hình.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Khu vực quảng trường/vỉa hè lát gạch bên phải có các chậu hoa lớn; xe buýt đặt quá sát camera (713×316 px) và đầu xe đâm trực tiếp vào chậu hoa trên vỉa hè, trông rất thiếu thực tế. Phía xa bên phải có bóng dáng một vật thể/xe màu đỏ mờ nhưng chủ yếu cảnh vẫn trống vắng và không thấy hạt mưa.
- Nhận xét nhãn: `bus #1` (713×316, vis=0.99) và `person #3` (46×156, vis=1.00) có nhãn sát. Tuy nhiên `car #4` ở ngay dưới gầm xe buýt chỉ rộng 77×5 px (55 pixel, vis=0.012) — hoàn toàn chỉ là một vệt mỏng không thể nhận diện bằng mắt thường, cần lọc bỏ khỏi nhãn huấn luyện để tránh gây nhiễu cho detector.
- Cần cải thiện kịch bản: Lọc tự động các nhãn có `visibility < 0.15` hoặc diện tích/chiều cao quá nhỏ (`h < 15 px`), giữ khoảng cách xe buýt tối thiểu 10–12 m đúng S-01 (frame này xe buýt quá gần) và tránh đặt xe đè lên chậu cây/vỉa hè.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư yên tĩnh có hàng rào và nhà 2 tầng bên phải, tường bê tông bên trái; xe buýt chắn ngang đường với đầu xe chạm sát mép vỉa hè. Không có bất kỳ xe khác hay người đi bộ phụ nào, mặt đường chỉ có độ bóng nhẹ kiểu nhựa giả chứ chưa thể hiện đêm mưa nặng hạt theo S-01.
- Nhận xét nhãn: `bus #1` (628×255, vis=0.98) và `person #3` (44×138, vis=1.00) được gán box và mask chính xác, không có đối tượng vis thấp hay bỏ sót. Tuy nhiên bố cục quá đơn điệu, người đi bộ không hề bị xe buýt che khuất.
- Cần cải thiện kịch bản: Đổi hướng xe buýt chạy song song hoặc hơi chéo so với làn đường, bổ sung người đi bộ băng qua từ sau xe buýt (bị che 30–60%) và tăng số lượng xe đang đỗ hoặc di chuyển trong khu dân cư.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Giao lộ gần tòa nhà gạch đỏ bên phải; xuất hiện `car #12` ở bên trái nhưng xe con này lại đang đỗ/chạy ngay trên vỉa hè cao bên trái (lỗi vị trí phi thực tế). Xe buýt vẫn chắn ngang hết hai làn đường, ánh sáng đêm thiếu mưa rơi rõ rệt và sương mù gần như bằng 0.
- Nhận xét nhãn: `bus #1` (554×228, vis=0.99), `person #3` (38×119, vis=1.00) và `car #12` (207×71, vis=0.94, bị cắt nhẹ mép trái ảnh) đều có box và mask sát. Riêng `car #7` (82×18, vis=0.18) chỉ lộ một dải gầm xe rất hẹp dưới bụng xe buýt, khó nhận ra là ô tô — nên cân nhắc lọc bỏ theo ngưỡng visibility < 0.2 hoặc chiều cao < 20 px.
- Cần cải thiện kịch bản: Ràng buộc xe con spawn đúng trên làn đường (waypoint driving lane), áp dụng bộ lọc visibility/kích thước tối thiểu cho nhãn xe bị che dưới gầm xe buýt, và tăng cường hiệu ứng mưa/vệt nước.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Bối cảnh nằm hoàn toàn **bên trong hầm chui** (tường ốp gạch trắng, trần bê tông có đèn tuýp và trụ hầm bên trái), sai hoàn toàn với kịch bản S-01 (đêm mưa ngoài trời, mặt trời −8°). Xe buýt chắn ngang bịt kín đường hầm từ trụ bê tông sang sát tường gạch, trong khi mặt đường bên trong hầm vẫn phản chiếu ướt sũng một cách phi lý.
- Nhận xét nhãn: `bus #1` (606×260, vis=0.99) và `person #3` (49×138, vis=1.00) có nhãn sát. Tuy nhiên `car #2` (38×9, vis=0.031, chỉ 185 px) là một khe cực nhỏ lộ ra dưới đuôi xe buýt ngay sau chân `person #3` — cần lọc bỏ vì gây nhiễu nhãn nặng.
- Cần cải thiện kịch bản: Loại bỏ các waypoint trong hầm chui/đường ngầm khỏi danh sách điểm sinh kịch bản ngoài trời mưa, và đặt ngưỡng lọc `visibility >= 0.15` để loại các mẩu xe lộ dưới gầm xe buýt.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Phố đô thị có tòa nhà trắng gắn nhiều cục nóng điều hòa bên phải; bánh trước xe buýt leo hẳn lên vỉa hè sát mặt tiền tòa nhà. Vẫn chỉ có đúng một mẫu người `person #3` đi ngang trước xe buýt, không có phương tiện nào khác và hiệu ứng mưa 42 / sương 12 không thể hiện rõ trên khung hình.
- Nhận xét nhãn: Box và mask của `bus #1` (614×275, vis=0.99) và `person #3` (43×133, vis=1.00) chính xác, không thiếu vật thể nào và không có nhãn nhiễu vis thấp.
- Cần cải thiện kịch bản: Chỉnh vị trí spawn để xe buýt không leo vỉa hè, giảm kích thước chiếm dụng ngang của xe buýt bằng cách thay đổi góc quay (yaw) và khoảng cách camera (10–18 m), đồng thời thêm người đi bộ thứ hai ở phía sau hoặc rìa xe buýt.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Khúc cua khu ngoại ô tối với nhà mái gỗ và bãi cỏ ven đường; xe buýt đặt nằm ngang chắn cả khúc cua với đầu xe thò sang phần thảm cỏ bên phải. Mặt đường lộ rõ các mảng texture hình vuông lặp lại trông khá giả (CG), không thấy hạt mưa, và chỉ có 1 xe buýt + 1 người đi bộ.
- Nhận xét nhãn: `bus #1` (604×255, vis=0.98) và `person #3` (45×129, vis=1.00) có box/mask khớp tốt, không bỏ sót đối tượng. Bóng đổ dưới chân người có phần hơi rời rạc nhưng không ảnh hưởng đến vùng nhãn.
- Cần cải thiện kịch bản: Không đặt xe buýt ngang khúc cua hay đè lên bãi cỏ; thêm xe đi ngược chiều có bật đèn pha để tạo độ tương phản ánh sáng đêm thực tế hơn và tăng cường hiệu ứng mưa rơi.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đoạn đường thẳng có tường gạch thấp và hàng cây bên phải; mặt đường phía trước hiển thị rõ các ô vuông texture lặp lại thiếu chân thực. Xe buýt tiếp tục chắn ngang toàn bộ làn đường, chỉ có `person #3` ở chính giữa và hoàn toàn vắng bóng các xe lưu thông khác (mới dùng 1 bus, 1 person trong khi S-01 cho phép tới 40 xe, 20 người).
- Nhận xét nhãn: `bus #1` (544×239, vis=0.99) và `person #3` (38×115, vis=1.00) đều có box và mask rất sát, không bị sót hay có nhãn nhiễu. Dù vậy dữ liệu lặp lại bố cục y hệt các ảnh trước (01, 03, 06, 09).
- Cần cải thiện kịch bản: Đa dạng hóa loại xe buýt/xe khách, đổi vị trí tương đối giữa người và xe buýt (cho người bước ra từ đầu hoặc đuôi xe thay vì luôn đứng trước hông xe), và thêm lưu lượng xe xung quanh.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Khu chung cư nhiều tầng có cửa gara bên phải; xe buýt nằm rất gần camera (chiếm 680×302 px, hơn 70% bề ngang ảnh), tạo cảm giác bức tường màu vàng che kín toàn bộ hậu cảnh. `person #3` đứng ngay trước bánh sau xe buýt, không thấy mưa hay sương mù, và không có xe con nào xuất hiện dù có 34 vật thể bị khuất phía sau trong JSON.
- Nhận xét nhãn: `bus #1` (680×302, vis=0.98) và `person #3` (52×146, vis=1.00) có mask và box chính xác. Việc xe buýt quá gần và chắn ngang toàn khung hình vô tình che khuất hết 34 phương tiện/người phía sau, làm lãng phí mật độ giao thông đã sinh.
- Cần cải thiện kịch bản: Tăng khoảng cách từ camera đến xe buýt lên 12–20 m và xoay góc xe buýt song song làn đường để không bịt kín tầm nhìn tới các phương tiện và người đi bộ phía sau.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Lặp lại đúng đoạn đường tường chắn bê tông bên phải giống ảnh 02 và 04; đèn pha xe buýt rọi thẳng vào bức tường chắn cách đầu xe chỉ vài chục cm, cực kỳ phi thực tế. Phía sau đuôi xe buýt lấp ló một phần xe con (`car #17`), nhưng mưa và sương mù vẫn gần như không thấy.
- Nhận xét nhãn: `bus #1` (533×216, vis=0.99) và `person #3` (36×113, vis=1.00) sát vật. `car #17` (23×29, vis=0.265) lộ phần góc đầu xe bên trái đuôi xe buýt — tuy nhỏ nhưng có thể giữ làm ca che khuất khó; ngược lại `car #2` (80×6, vis=0.028, 144 px) chỉ là dải đen mảnh dưới gầm sau xe buýt, chắc chắn phải lọc bỏ.
- Cần cải thiện kịch bản: Tránh lặp lại vị trí đường tường chắn trong Town03, kiểm tra khoảng trống phía trước đầu xe buýt để không hướng thẳng vào tường, và lọc tự động các box có `visibility < 0.1` hoặc chiều cao `< 15 px`.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Tiếp tục lặp lại đúng góc đường tường chắn bê tông bên phải và giao lộ rẽ giống hệt ảnh 04 (chỉ khác vị trí `person #3` và xe con bên phải gần hơn một chút). Đuôi xe buýt vẫn trèo lên vỉa hè trái, ánh sáng đèn đường và đèn pha xe con ổn nhưng vẫn thiếu hạt mưa và sương mù của S-01.
- Nhận xét nhãn: `bus #1` (615×263, vis=0.99), `person #3` (48×140, vis=1.00) và `car #14` (181×59, vis=0.97, hơi chạm mép phải khung hình) đều có box và mask rất chuẩn xác, nên giữ nguyên cả 3 nhãn.
- Cần cải thiện kịch bản: Giảm sự trùng lặp điểm spawn trên bản đồ (chỉ lấy tối đa 1–2 frame cho mỗi đoạn đường hoặc thêm bản đồ khác như Town05/Town10), và đưa thêm người đi bộ bị che khuất một phần phía sau xe buýt hoặc xe con.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Lần thứ 4 lặp lại đoạn đường tường chắn bê tông + dải phân cách xám (giống 02, 04, 13, 14); bánh sau xe buýt đè lên dải phân cách và đầu xe áp sát tường bê tông. Dù trong JSON có tới 41 đối tượng bị che khuất (`hid=41`), trong ảnh chỉ thấy duy nhất `bus #1` và `person #3` đi gần mũi xe.
- Nhận xét nhãn: `bus #1` (564×230, vis=0.98) và `person #3` (38×122, vis=1.00) được gắn nhãn chuẩn, sát viền. Không có vật thể bị sót hay nhãn nhiễu vis thấp.
- Cần cải thiện kịch bản: Phân bố lại seed/vị trí spawn đều khắp bản đồ thay vì tập trung vào một đoạn đường, và đặt xe buýt dọc theo làn đường để các xe khác trong số 41 đối tượng nền có thể lọt vào khung hình thay vì bị che sạch.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Phố dân cư có ghế băng, thùng rác và hàng rào cây bên phải; điểm tốt hiếm hoi là có **2 người đi bộ** với ngoại hình khác nhau (`person #3` đang băng qua đường và `person #7` là nữ mặc áo sát nách đứng trên vỉa hè phải). Tuy nhiên đầu xe buýt chắn ngang đường và gần như đâm sát vào vị trí `person #7`, vẫn không thấy mưa rơi rõ.
- Nhận xét nhãn: `bus #1` (629×271, vis=0.98), `person #3` (48×145, vis=1.00) và `person #7` (53×187, vis=1.00) đều có mask và box sát vật; box gương chiếu hậu của xe buýt hơi giao với cạnh trái box `person #7` là hợp lý theo tọa độ 2D. Nên giữ frame này vì có thêm sự đa dạng người đi bộ.
- Cần cải thiện kịch bản: Tiếp tục tăng số lượng và sự đa dạng của người đi bộ (thêm trẻ em, người mang ô/áo mưa, người đứng chờ xe buýt) nhưng giữ khoảng cách an toàn hợp lý giữa đầu xe buýt và người trên vỉa hè.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đoạn đường gần cầu vượt bên trái và tường gạch bên phải; xe buýt đặt quá gần (656×298 px) chắn gần kín khung hình, mặt đường lộ rõ các ô vuông texture lặp lại và hoàn toàn không thấy hạt mưa hay sương mù. Không có xe con nào khác trong cảnh.
- Nhận xét nhãn: `bus #1` (656×298, vis=0.98) và `person #3` (53×148, vis=1.00) có box/mask chính xác, không sót nhãn và không có vật vis thấp. Tuy nhiên `person #3` lại đứng gần rìa trái trước hông xe, hoàn toàn lộ 100%, thiếu tính thử thách cho mô hình.
- Cần cải thiện kịch bản: Đổi khoảng cách và góc tiếp cận của xe ego (camera) so với xe buýt, thêm người đi bộ đang bước ra từ sau đầu/đuôi xe buýt (visibility 0.4–0.8) và cải thiện shader mặt đường ướt + hạt mưa.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Đường hai làn nhỏ có hàng rào gỗ trắng bên phải; xe buýt chiếm tới 726×292 px (lớn nhất nhì trong cả lô), đuôi xe trèo lên vỉa hè trái còn mũi xe gần như chạm hàng rào gỗ bên phải. Đường hoàn toàn vắng xe cộ khác và không thấy mưa hay sương mù đúng thông số S-01.
- Nhận xét nhãn: `bus #1` (726×292, vis=0.99) và `person #3` (52×163, vis=1.00) có box và mask sát đối tượng, không bỏ sót. Tuy vậy khung hình quá chật và lặp lại mô-típ cũ.
- Cần cải thiện kịch bản: Giới hạn kích thước tương đối của xe buýt (không spawn quá gần < 10 m) và tránh đường hẹp hơn chiều dài xe buýt khi đặt xe quay ngang; thêm phương tiện chạy ngược chiều hoặc đỗ ven đường.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có dãy nhà gạch đỏ sáng đèn và đèn giao thông đỏ hai bên; xe buýt đỗ ngang ngay trên vạch dừng ngã tư, `person #3` đi ngang trước xe ở tư thế nghiêng rất hẹp. Bối cảnh ngã tư nhìn khá thật hơn các ảnh tường chắn, nhưng vẫn vắng hoàn toàn xe khác và thiếu hạt mưa rơi.
- Nhận xét nhãn: `bus #1` (582×237, vis=0.99) và `person #3` (27×126, vis=1.00, bề ngang hẹp do góc nhìn nghiêng sát chân) có box và mask chuẩn. Không có đối tượng bị sót hoặc vis thấp.
- Cần cải thiện kịch bản: Cho dòng xe dừng chờ đèn đỏ ở các hướng giao cắt và thêm người đi bộ trên vạch qua đường, đồng thời tăng cường mưa rơi và phản chiếu đèn tín hiệu trên mặt đường ướt.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Đoạn đường chạy dưới gầm cầu cạn đường sắt trên cao; mũi xe buýt và gương chiếu hậu bên phải gần như đâm dính vào trụ bê tông lớn của cầu cạn. Ánh sáng dưới gầm cầu có tương phản thú vị, nhưng vẫn thiếu mưa rơi, không có xe cộ lưu thông khác và lặp lại đúng một người đi bộ `person #3`.
- Nhận xét nhãn: `bus #1` (594×258, vis=0.99) và `person #3` (41×128, vis=1.00) có mask và box chính xác (bao trọn cả gương chiếu hậu áp sát trụ cầu). Không có nhãn nhiễu hay bỏ sót.
- Cần cải thiện kịch bản: Thêm kiểm tra khoảng cách tới trụ cầu/cột điện trước khi đặt xe buýt, đồng thời bổ sung thêm xe chạy dọc dưới gầm cầu cạn và người đi bộ bị trụ cầu hoặc xe buýt che khuất một phần.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Ngã tư gần cầu vượt có đèn tín hiệu đỏ; điểm rất đáng giá là có `car #4` đang bật đèn pha ló đầu ra từ phía sau đuôi xe buýt bên trái, tạo tình huống che khuất tự nhiên hơn hẳn đa số ảnh trong lô. Tuy nhiên xe buýt vẫn nằm ngang gần kín làn đường và chưa thấy mưa rơi rõ rệt.
- Nhận xét nhãn: `bus #1` (687×271, vis=0.98) và `person #3` (54×154, vis=1.00) sát vật; `car #4` (129×77, vis=0.58) bị xe buýt che gần một nửa nhưng nhìn rất rõ đầu xe và đèn pha nên **nên giữ** làm mẫu che khuất chất lượng. Ngược lại `car #2` (6×2 px, vis=0.001, chỉ 9 pixel) là một chấm nhỏ li ti cạnh bánh sau xe buýt, bắt buộc phải lọc bỏ.
- Cần cải thiện kịch bản: Áp dụng ngưỡng lọc cứng (`visibility >= 0.15` và `visible_pixels >= 200`) để tự động loại bỏ các chấm nhãn siêu nhỏ như `car #2`, đồng thời nhân rộng kiểu bố cục có xe/người bị che khuất một phần như `car #4`.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Lại một frame nằm hoàn toàn **bên trong hầm chui** (tương tự ảnh 08), trái ngược với bối cảnh đêm mưa ngoài trời của S-01. Trụ hầm bê tông rất lớn ở bên trái che khuất một phần đuôi xe buýt, còn đầu xe buýt hướng gần sát vào tường gạch trắng của đường hầm.
- Nhận xét nhãn: `bus #1` (552×249, vis=0.86) có mask cắt rất chuẩn theo mép trụ hầm và box bám sát phần nhìn thấy; `person #3` (44×137, vis=1.00) chính xác. Dù nhãn đẹp về mặt kỹ thuật, ngữ cảnh xe buýt quay ngang trong hầm là phi thực tế.
- Cần cải thiện kịch bản: Loại trừ hoàn toàn các đoạn hầm chui khi sinh kịch bản S-01 (đêm mưa ngoài trời); nếu muốn có ca che khuất bởi trụ cầu, nên dùng cầu vượt ngoài trời với xe buýt chạy đúng chiều làn đường.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Đường phố ngay dưới gầm cầu sắt trên cao, có ghế gỗ bên trái và cửa kính mặt tiền bên phải; bánh trước xe buýt leo hẳn lên vỉa hè phải sát cửa hàng. Khung cảnh khá sáng nhờ đèn dưới cầu, không thấy mưa hay sương mù, và chỉ có đúng 1 xe buýt + 1 người đi bộ.
- Nhận xét nhãn: `bus #1` (683×282, vis=0.98) và `person #3` (49×153, vis=1.00) được gán nhãn sát, không bỏ sót vật thể và không có nhãn nhiễu vis thấp.
- Cần cải thiện kịch bản: Chỉnh khoảng cách đặt xe buýt xa hơn và không để bánh xe leo lên vỉa hè, bổ sung thêm người đi bộ trên vỉa hè hai bên và xe đang lưu thông trên đường.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Lỗi mô phỏng nặng nhất cả lô — bối cảnh ở đoạn cong **trong hầm chui**, và một trụ bê tông khổng lồ nằm chắn/đâm xuyên cắt đôi thân xe buýt thành hai khúc rời nhau! Ngoài ra `person #3` đứng ngay sát nền trụ bê tông tối đen nên rất khó nhìn trong ảnh RGB, hoàn toàn sai kịch bản đêm mưa ngoài trời S-01.
- Nhận xét nhãn: `bus #1` (628×274, vis=0.66) bị trụ hầm tách thành hai mảng mask rời nhưng bounding box vẫn nối liền bao cả trụ bê tông ở giữa; `person #3` (53×150, vis=1.00) sát người. Nên **loại bỏ hoàn toàn** ảnh này khỏi tập huấn luyện vì lỗi hình học xuyên trụ phi thực tế.
- Cần cải thiện kịch bản: Cấm spawn trong hầm chui và bật kiểm tra va chạm 3D (bounding-volume collision check) với toàn bộ vật tĩnh (trụ hầm, cột, tường, cây) trước khi xuất frame.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Giao lộ ban đêm có vạch kẻ người đi bộ (zebra crosswalk) rõ nét, độ tối nền khá gần với không khí đêm chập tối của S-01 nhất trong lô, dù vẫn thiếu hạt mưa rơi. Có `car #6` bật đèn pha ló đầu ra phía trước mũi xe buýt, còn `person #3` đang bước đúng trên vạch qua đường.
- Nhận xét nhãn: `bus #1` (547×248, vis=0.99) và `person #3` (33×117, vis=1.00) sát vật. `car #6` (57×36, vis=0.46) bị xe buýt che một nửa nhưng vẫn nhận diện rõ phần đầu xe và đèn pha nên **nên giữ**; ngược lại `car #2` (3×3 px, vis=0.002, chỉ 7 pixel) là một điểm nhiễu vô nghĩa dưới gầm sau xe buýt, cần lọc bỏ.
- Cần cải thiện kịch bản: Giữ phong cách ánh sáng tối + vạch qua đường như frame này nhưng xoay xe buýt chạy đúng chiều làn đường (không đỗ ngang chắn vạch), thêm hiệu ứng mưa nặng hạt và tự động lọc bỏ các nhãn dưới 20×20 px hoặc `vis < 0.15`.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Lặp lại đoạn đường dưới cầu cạn đường sắt giống ảnh 20 (chỉ dịch vị trí nhẹ); đầu xe buýt sát vỉa hè bên phải, mặt đường phía trước lại lộ rõ mảng ô vuông texture giả. Phía rất xa dọc theo cầu cạn bên trái có một chấm sáng nhỏ là xe con, còn lại toàn bộ khung hình vắng vẻ và không có mưa/sương.
- Nhận xét nhãn: `bus #1` (654×279, vis=0.99) và `person #3` (48×146, vis=1.00) gán nhãn chuẩn. Tuy nhiên `car #4` (9×4 px, vis=1.00, 27 pixel) ở quá xa chỉ là một vệt mờ li ti nhỏ hơn nhiều so với ngưỡng 20×20 px — nên lọc bỏ để không làm rối quá trình huấn luyện detector.
- Cần cải thiện kịch bản: Lọc bỏ các đối tượng ở quá xa (kích thước box `< 20×20 px` kể cả khi `vis=1.00`), giảm lặp lại góc đường dưới cầu cạn và tăng mật độ xe ở khoảng cách trung bình (15–40 m).

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Đoạn đường dốc nối hầm/hẻm hẹp bị tường bê tông tối đen bên trái che mất khoảng 1/3 bên trái khung hình và tường chắn bên phải áp sát đầu xe buýt. Ánh sáng rất tối, xe buýt bị kẹt ngang giữa hai bức tường, `person #3` đứng sát mép tường trái, và vẫn không thấy mưa rơi rõ.
- Nhận xét nhãn: `bus #1` (492×243, vis=0.80) có mask bám sát mép tường tối bên trái che mất phần đuôi xe; `person #3` (29×131, vis=1.00) sát thân người ở góc nghiêng hẹp. Không có nhãn nhiễu nhưng bố cục kẹt tường rất phi thực tế.
- Cần cải thiện kịch bản: Tránh spawn kịch bản tại các đường dẫn hầm chật hẹp giữa hai bức tường, tăng nguồn sáng đèn pha xe ego/đèn đường hợp lý hơn và đặt xe buýt chạy dọc theo làn đường.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Đường phố đô thị rộng gần tòa nhà chung cư bên phải; điểm tốt là có **2 người đi bộ** khác nhau: `person #3` đang băng qua sát đầu xe buýt và `person #29` (mặc áo sơ mi kẻ) đứng trên vỉa hè bên phải. Dù vậy vẫn không thấy xe cộ nào khác dù JSON ghi nhận 35 đối tượng bị che khuất phía sau, và mưa/sương chưa rõ.
- Nhận xét nhãn: `bus #1` (670×274, vis=0.98), `person #3` (53×152, vis=1.00) và `person #29` (40×92, vis=1.00) đều có box và mask rất sát, rõ nét, nên giữ cả 3 nhãn.
- Cần cải thiện kịch bản: Phát huy việc sinh nhiều mẫu người đi bộ đa dạng như `person #29`, nhưng cần xoay góc xe buýt để không che khuất toàn bộ 35 phương tiện/người phía sau và bổ sung hiệu ứng mưa rơi thực tế.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư rộng có đảo phân cách bên trái và đèn tín hiệu (xanh bên trái, đỏ bên phải); đầu xe buýt chắn ngang sát vạch dừng và gần như đâm trực tiếp vào cột đèn trắng bên phải. Đường trống hoàn toàn không có xe khác và thiếu hiệu ứng mưa rơi/sương mù theo S-01.
- Nhận xét nhãn: `bus #1` (598×245, vis=0.98) và `person #3` (40×131, vis=1.00) có mask và box chính xác (bao cả gương chiếu hậu áp sát cột đèn). Không bỏ sót vật thể và không có nhãn nhiễu vis thấp.
- Cần cải thiện kịch bản: Kiểm tra va chạm với cột đèn giao thông khi spawn, thêm dòng xe đi qua ngã tư theo tín hiệu đèn xanh/đỏ, và tăng hạt mưa cùng độ phản chiếu ánh đèn trên mặt đường.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Lần thứ 6 lặp lại cùng một đoạn đường tường chắn bê tông bên phải (giống 02, 04, 13, 14, 15); đèn pha xe buýt chiếu thẳng trực diện vào tường bê tông cách mũi xe chưa đầy 1 m. Chỉ thấy 1 xe buýt và 1 người đi bộ quen thuộc `person #3`, không thấy mưa rơi hay sương mù.
- Nhận xét nhãn: `bus #1` (539×226, vis=0.99) và `person #3` (38×117, vis=1.00) có nhãn chuẩn. Riêng `car #2` (81×11 px, vis=0.094, 428 px) chỉ lộ một dải mảnh dưới gầm đuôi xe buýt, gần như không thể nhận ra là ô tô — cần lọc bỏ để tránh nhiễu nhãn.
- Cần cải thiện kịch bản: Cấm lặp lại các tọa độ spawn quá gần nhau trên Town03, chỉnh hướng xe buýt chạy dọc làn đường thay vì đâm đầu vào tường, và tự động loại bỏ các nhãn có `visibility < 0.15` hoặc chiều cao `< 20 px`.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Đặt xe buýt nằm ngang phi thực tế và xuyên vật thể (clipping):** Trong cả 30/30 ảnh, chiếc Mitsubishi Fuso Rosa duy nhất luôn bị đặt chắn vuông góc hết mặt đường, thường xuyên leo vỉa hè, đâm đầu vào tường chắn/cột đèn/chậu hoa (02, 05, 09, 13, 15, 20, 29, 30), thậm chí xuyên qua thân cây (02) hoặc bị trụ hầm cắt đôi thân xe (24). Hơn nữa, 4 ảnh (08, 22, 24, 27) bị spawn trong hầm chui, sai hoàn toàn bối cảnh ngoài trời mưa của S-01.
  2. **Thiếu đa dạng nghiêm trọng và không tạo được tình huống che khuất mục tiêu:** Toàn bộ 30 ảnh đều dùng đúng 1 mẫu xe buýt vàng và 1 mẫu người đi bộ chính `person #3` luôn đứng lộ 100% (`vis = 1.00`) ngay phía trước hông xe buýt thay vì ló ra từ sau xe buýt (không có ca người đi bộ bị xe buýt che khuất một phần nào). Chỉ có 2/30 ảnh (16, 28) thấy thêm người đi bộ thứ hai, và đa số ảnh không thấy xe nào khác vì xe buýt chắn ngang đã bịt kín 30–40 xe nền phía sau; nhiều vị trí bản đồ Town03 bị lặp lại tới 6 lần (đoạn tường chắn ở ảnh 02, 04, 13, 14, 15, 30).
  3. **Thời tiết chưa đạt kịch bản và tồn tại nhãn nhiễu visibility siêu thấp:** Dù S-01 yêu cầu mưa 42, mây 66, sương 12, hầu hết ảnh chỉ có mặt đường bóng nhẹ (nhiều chỗ lộ ô vuông texture lặp lại như 10, 11, 17, 26), hầu như không thấy hạt mưa, vệt nước bắn hay sương mù. Về nhãn tự động, có 7 đối tượng `car` bị che gần hết dưới gầm xe buýt hoặc quá xa với kích thước cực nhỏ (`vis` từ 0.001 đến 0.18, kích thước tới 3×3 px hoặc 6×2 px ở ảnh 05, 07, 08, 13, 21, 25, 26, 30) cần được lọc bỏ trước khi huấn luyện.
- Tình huống còn thiếu:
  - Người đi bộ (đặc biệt là trẻ em, người cao tuổi, người cầm ô/mặc áo mưa) bước ra đột ngột và **bị che khuất một phần** (`vis` 0.3–0.7) bởi đầu/đuôi xe buýt đang đỗ sát lề hoặc đang chạy song song.
  - Bối cảnh giao thông Việt Nam thực tế: ngõ hẹp ban ngày nhiều xe đỗ và người đi bộ, giờ tan tầm đông đúc có xe máy (người lái xe hai bánh) xen kẽ ô tô và xe buýt.
  - Điều kiện thời tiết và ánh sáng khó thực sự: mưa đêm nặng hạt có vệt nước/giọt mưa trên kính lái và ánh đèn phản chiếu mạnh, sương mù dày làm giảm tầm nhìn, hoặc ánh sáng ngược sáng chói (bình minh/hoàng hôn).
  - Các góc nhìn và khoảng cách đa dạng hơn cho xe buýt (đuôi xe, chéo 30–60°, khoảng cách 15–35 m) thay vì chỉ nhìn ngang 90° ở cự ly 8–12 m.
- Đề xuất kịch bản cho lần chạy sau:
  - **Vị trí & hình học:** Chạy trên nhiều bản đồ (Town03, Town05, Town10HD), lọc bỏ toàn bộ waypoint trong hầm chui, bật kiểm tra va chạm 3D với vỉa hè/cây/cột/tường và yêu cầu khoảng cách tối thiểu giữa các điểm spawn (≥ 50 m) để không lặp cảnh. Đặt xe buýt **đỗ sát lề hoặc chạy dọc/chéo 15–45°** ở khoảng cách 12–25 m thay vì quay ngang 90°.
  - **Nhân vật & mật độ:** Đa dạng hóa blueprint xe buýt/xe khách và ít nhất 10–15 blueprint người đi bộ (kể cả trẻ em, nhiều màu áo tối/sáng); thiết kế trigger để người đi bộ xuất hiện từ phía **sau** đầu/đuôi xe buýt (tạo phân bố `vis` từ 0.3 đến 0.9), đồng thời bố trí 5–10 xe và người hiển thị thực sự trong tầm nhìn camera.
  - **Thời tiết & ánh sáng:** Tăng `precipitation` lên 70–85, `precipitation_deposits` lên 60–80, `fog_density` lên 25–45 (và thêm preset ngược sáng `sun_altitude_angle` 5–10° hoặc đêm hẳn −15° kết hợp đèn pha xe ego/đèn ngược chiều).
  - **Hậu xử lý nhãn tự động:** Áp dụng bộ lọc tự động loại bỏ mọi đối tượng có `visibility < 0.15` hoặc `width < 20 px` và `height < 20 px` (hoặc `visible_pixels < 200`), đồng thời chỉ giữ tối đa các ca `occluded` mà mắt người vẫn nhận diện được (như `car #4` ở ảnh 21 và `car #6` ở ảnh 25).
