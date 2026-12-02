# Ảnh sinh bằng AI

- Model / công cụ:
  - **Gemini Image Generation (Imagen / Antigravity Image Generator)**: sinh 15 ảnh chính (`g1_01`–`g1_04`, `g2_01`–`g2_03`, `g3_01`–`g3_02`, `g4_01`–`g4_04`, `g5_01`–`g5_02`) với độ phân giải gốc 16:9, chuẩn hóa về `960×540` PNG.
  - **FLUX (qua Pollinations.ai)**: sinh bổ sung 5 ảnh (`g2_04`, `g3_03`, `g3_04`, `g5_03`, `g5_04`) sau khi công cụ chính chạm giới hạn quota, chuẩn hóa về `960×540` PNG.
  - **Gán nhãn**: tiền nhận diện bằng `YOLO11m` kết hợp rà soát trực quan, chỉnh sửa thủ công (xóa nhãn nhiễu nắp ca-pô xe ego, sửa nhãn nhầm lớp, bổ sung đối tượng bị sót và gắn cờ `occluded`/`truncated`), xuất chuẩn CVAT 1.1 (`ai_images/boxes.xml`) và kiểm tra hợp lệ bằng `simkit.cvat.parse_xml`.

- Prompt (ghi các prompt đã dùng):
  - **Nhóm G1 (Trẻ em xuất hiện từ sau xe buýt đang đỗ — 4 ảnh `g1_01`–`g1_04`):**
    - `dashcam photo, Vietnamese residential street, child stepping out from behind a parked bus, daytime/afternoon/overcast variations, tube houses, overhead wires, realistic windshield POV, no text or watermarks`
  - **Nhóm G2 (Đêm mưa, người băng qua đường — 4 ảnh `g2_01`–`g2_04`):**
    - `dashcam photo, Hanoi / Ho Chi Minh City street at night, heavy rain, pedestrian with umbrella or raincoat crossing wet road, city bus and cars with headlights and taillights, wet road reflections, raindrops on windshield`
  - **Nhóm G3 (Ngõ hẹp ban ngày, nhiều người và xe đỗ — 4 ảnh `g3_01`–`g3_04`):**
    - `dashcam photo, narrow Vietnamese residential alley, tube houses, overhead wires, parked cars on side, people walking or emerging from doorways, daytime`
  - **Nhóm G4 (Sương mù hoặc ngược sáng — 4 ảnh `g4_01`–`g4_04`):**
    - Sương mù (`g4_01`–`g4_03`): `dashcam photo, Vietnamese highway/provincial road in dense morning fog, coach bus and cars ahead with glowing headlights/taillights, pedestrian on roadside`
    - Ngược sáng (`g4_04`): `dashcam photo, Vietnamese road facing strong low-angle sunset sun glare (backlight), windshield dust and lens flare, silhouetted bus, cars, motorbikes, pedestrian near crosswalk`
  - **Nhóm G5 (Giờ tan tầm đông đúc — 4 ảnh `g5_01`–`g5_04`):**
    - `dashcam photo, crowded Vietnamese city street / Hanoi intersection at rush hour, city buses, cars, dense motorbikes with riders, pedestrians crossing at zebra crosswalk`

- Số ảnh sinh ra: 22 (bao gồm 1 ảnh `g2_04` sinh lần đầu bị sai góc nhìn nắp xe/mờ nhòe và 1 ảnh thử nghiệm lỗi định dạng) — Số ảnh giữ lại: 20 (đủ 5 nhóm G1–G5, mỗi nhóm 4 ảnh).

- Lỗi thường gặp ở ảnh AI:
  - **Biến dạng chữ viết và biển số xe:** Chữ trên bảng hiệu cửa hàng, bảng tuyến xe buýt (ví dụ `g1_03`) và biển số xe thường bị méo nét, sai chính tả tiếng Việt hoặc vô nghĩa khi phóng to.
  - **Dính/chồng hình vật thể ở vùng đông đúc:** Khi yêu cầu nhiều người đi gần nhau (như 2 học sinh trong `g3_02` hoặc đám đông xe máy ở `g5_01`, `g5_02`), mô hình đôi khi gộp một phần cơ thể hoặc làm mờ ranh giới giữa người và xe máy.
  - **Sai góc nhìn dashcam hoặc dính watermark (ở model nhẹ/miễn phí):** Một số lần sinh đầu cho góc nhìn từ trên nóc xe thay vì từ sau kính lái hoặc có mờ nhòe ở hậu cảnh đêm mưa, cần lọc bỏ và tinh chỉnh prompt.
  - **Vật thể ở xa kém sắc nét:** Xe con và người đi bộ ở xa trong sương mù/mưa đêm dễ bị hòa vào nền, gây khó khăn khi xác định ranh giới box chính xác.

- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Ảnh AI hơn CARLA:**
    - Độ chân thực thị giác và bối cảnh bản địa vượt trội: tái hiện sát đường phố Việt Nam (nhà ống, dây điện chằng chịt, biển hiệu, xe buýt nội đô, áo mưa, nón lá, xe máy dày đặc) thay vì bản đồ châu Âu/Mỹ giả lập như Town03.
    - Hiệu ứng thời tiết và ánh sáng khó rất thuyết phục: giọt mưa trên kính lái, cần gạt nước, phản xạ đèn pha/đèn hậu trên mặt đường ướt, sương mù dày và chói ngược sáng tự nhiên hơn hẳn lô CARLA S-01.
    - Đa dạng đối tượng và tình huống dễ dàng chỉ bằng prompt: trẻ em đeo cặp sách bước ra từ sau xe buýt, người cầm ô/mặc áo mưa, ngõ hẹp, giờ tan tầm đông đúc.
  - **Ảnh AI kém CARLA:**
    - **Không có nhãn tự động chính xác tuyệt đối:** CARLA xuất sẵn bounding box 2D, instance/semantic segmentation mask và giá trị `visibility` ở mức từng pixel mà không tốn công người; trong khi ảnh AI bắt buộc phải tự gán nhãn (hoặc hậu kiểm kỹ sau pre-label) và rất tốn công ở các cảnh đông như G5.
    - **Khó kiểm soát chính xác hình học và tham số vật lý:** Không thể ấn định chính xác khoảng cách 10–12 m, góc yaw của xe buýt, hay giữ nhất quán cùng một chuỗi frame liên tiếp theo thời gian (temporal consistency) như mô phỏng 3D.
    - **Dễ phát sinh lỗi giải phẫu/chi tiết ảo (hallucination):** Chữ viết sai, người/xe bị dính hình hoặc tỷ lệ bất thường đòi hỏi bước kiểm duyệt (QC) thủ công trước khi đưa vào tập huấn luyện.
