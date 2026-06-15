---
tags:
  - nckh
  - pham-thu
author: Phạm Thu
source: Facebook Group Scrape
---
# NGÀY 21: PHÂN TÍCH NHÂN TỐ KHÁM PHÁ (EFA) TRONG NGHIÊN CỨU ĐỊNH LƯỢNG

- [ ] **Đã đọc**

**Thông tin bài viết:**
- **Tác giả:** Phạm Thu (Moderator)
- **Series:** 30 ngày làm nghiên cứu khoa học từ con số 0
- **Ngày đăng:** 2026-05-21
- **Nguồn:** [Người dùng cung cấp - Facebook Group Scrape]

---

## 📋 NỘI DUNG ĐÃ ĐỊNH DẠNG

Phân tích nhân tố khám phá (EFA) là bước chuyển tiếp quan trọng sau Cronbach's Alpha, giúp tinh chỉnh thang đo và xác định cấu trúc các nhóm nhân tố trước khi tiến hành các kiểm định chuyên sâu.

### 1. EFA là gì?
- Là kỹ thuật rút gọn tập hợp các biến quan sát thành các nhóm nhân tố có ý nghĩa dựa trên sự tương quan.
- Giúp kiểm tra xem các câu hỏi (biến quan sát) có thực sự "gom" đúng nhóm theo kỳ vọng lý thuyết hay không.

### 2. Mục tiêu của EFA
- **Xác định cấu trúc tiềm ẩn:** Xem các biến gộp lại thành bao nhiêu nhóm.
- **Đánh giá mức độ đại diện:** Kiểm tra từng biến quan sát đóng góp thế nào vào nhân tố.
- **Loại bỏ biến "rác":** Loại các biến tải thấp, tải chéo vào nhiều nhân tố hoặc không phù hợp lý thuyết.

### 3. Điều kiện thực hiện EFA
Trước khi phân tích, cần đạt 2 chỉ số:
- **Hệ số KMO (Kaiser-Meyer-Olkin):** 
    - 0.8 – 1.0: Rất phù hợp.
    - 0.5 – 0.8: Đạt yêu cầu/Phù hợp.
    - Dưới 0.5: Không phù hợp.
- **Kiểm định Bartlett’s Test:** Giá trị **p < 0.05** (có ý nghĩa thống kê).

### 4. Quy trình thực hiện trên SPSS
1. **Analyze → Dimension Reduction → Factor.**
2. Chọn phương pháp trích: **Principal Component Analysis**.
3. Phép xoay: **Varimax**.
4. Tiêu chuẩn trích: **Eigenvalue > 1**.

### 5. Diễn giải kết quả EFA
- **Hệ số tải nhân tố (Factor Loading):**
    - **> 0.5:** Đạt yêu cầu (tốt).
    - **0.4 - 0.5:** Cân nhắc.
    - **< 0.4:** Loại bỏ.
- **Tổng phương sai trích (Total Variance Explained):** Nên đạt từ **50% trở lên**.
- **Số nhân tố trích được:** Dựa vào Eigenvalue > 1 và đối chiếu với khung lý thuyết.

### 6. Khi nào cần loại biến?
- Hệ số tải thấp (< 0.5).
- Tải chéo (biến xuất hiện ở 2 nhân tố với hiệu số hệ số tải nhỏ hơn 0.3).
- Không phù hợp với định nghĩa của nhóm nhân tố theo lý thuyết.
- Làm giảm tính hội tụ/phân biệt của thang đo.

---

## 📄 BẢN GỐC (RAW TEXT)

"PHÂN TÍCH NHÂN TỐ KHÁM PHÁ (EFA) TRONG NGHIÊN CỨU ĐỊNH LƯỢNG
Sau khi thang đo đã đạt độ tin cậy qua Cronbach’s Alpha, bước tiếp theo trong quy trình phân tích dữ liệu là tiến hành phân tích nhân tố khám phá (Exploratory Factor Analysis – EFA). Đây là bước giúp xác định cấu trúc các thang đo, kiểm tra xem các biến quan sát có thực sự đại diện cho các khái niệm lý thuyết hay không, đồng thời loại bỏ những biến không phù hợp.
EFA được xem là cây cầu nối giữa dữ liệu thực tế và mô hình lý thuyết, là tiền đề quan trọng trước khi chạy hồi quy hoặc mô hình cấu trúc tuyến tính.
EFA LÀ GÌ
Phân tích nhân tố khám phá là kỹ thuật giúp rút gọn tập hợp các biến quan sát thành những nhóm nhân tố có ý nghĩa, dựa trên mức độ tương quan giữa chúng. Nói một cách đơn giản, EFA cho biết các câu hỏi trong bảng khảo sát có đang gom đúng nhóm theo thang đo lý thuyết hay không.
Ví dụ, nếu bạn có thang đo chất lượng dịch vụ gồm các biến quan sát liên quan đến nhân viên, cơ sở vật chất và quy trình phục vụ, EFA sẽ kiểm tra xem liệu các câu hỏi này có tập trung vào cùng một nhóm nhân tố như bạn kỳ vọng hay không.
MỤC TIÊU CỦA EFA
EFA được sử dụng với ba mục tiêu chính.
Thứ nhất là xác định cấu trúc tiềm ẩn của thang đo, xem các biến quan sát có thể gộp lại thành bao nhiêu nhóm.
Thứ hai là đánh giá mức độ đại diện của từng biến quan sát đối với nhân tố mà nó thuộc về.
Thứ ba là loại bỏ những biến không phù hợp, chẳng hạn biến tải thấp, biến tải vào nhiều nhân tố hoặc biến có hệ số tương quan thấp.
Nhờ vậy, EFA giúp tinh chỉnh thang đo để đảm bảo tính chặt chẽ, phù hợp và nhất quán trước khi chạy các phân tích chuyên sâu.
ĐIỀU KIỆN ĐỂ THỰC HIỆN EFA
Trước khi chạy EFA trên SPSS, bạn cần kiểm tra hai chỉ số then chốt:
Hệ số KMO (Kaiser-Meyer-Olkin)
Chỉ số này đo mức độ tương quan giữa các biến có đủ mạnh để tiến hành phân tích nhân tố hay không.
KMO từ 0.8 đến 1: rất phù hợp
Từ 0.7 đến dưới 0.8: phù hợp
Từ 0.6 đến dưới 0.7: chấp nhận được
Dưới 0.5: dữ liệu không phù hợp để chạy EFA
Kiểm định Bartlett’s Test
Kết quả kiểm định cần có giá trị p nhỏ hơn 0.05 để khẳng định các biến có tương quan với nhau, đủ điều kiện tiến hành phân tích.
Nếu cả hai chỉ số đều đạt yêu cầu, bạn có thể tiếp tục thực hiện EFA.
CÁCH CHẠY EFA TRÊN SPSS
Bạn có thể thực hiện EFA theo ba bước chính:
Bước 1: Chọn Analyze → Dimension Reduction → Factor.
Bước 2: Đưa các biến quan sát vào ô phân tích, chọn phương pháp trích Principal Component Analysis và phép xoay Varimax.
Bước 3: Chọn phương án trích nhân tố theo tiêu chuẩn Eigenvalue lớn hơn 1 và yêu cầu hiển thị hệ số tải nhân tố (Factor Loading).
Sau khi chạy lệnh, SPSS sẽ tạo ra bảng kết quả với các thông tin quan trọng như ma trận tải nhân tố và tổng phương sai trích.
CÁCH ĐỌC VÀ DIỄN GIẢI KẾT QUẢ EFA
EFA tập trung vào ba thành phần chính:
Hệ số tải nhân tố (Factor Loading)
Đây là chỉ số cho biết biến quan sát đại diện tốt cho nhân tố hay không.
Từ 0.5 trở lên: đạt yêu cầu
Từ 0.4 đến dưới 0.5: cân nhắc
Dưới 0.4: nên loại bỏ
Một biến quan sát chỉ thuộc về một nhân tố duy nhất. Nếu biến có tải cao ở nhiều nhân tố, bạn cần xem xét loại bỏ hoặc điều chỉnh thang đo.
Tổng phương sai trích (Total Variance Explained)
Chỉ số này cho biết các nhân tố rút trích được giải thích bao nhiêu phần trăm biến thiên của dữ liệu.
Thông thường, tổng phương sai trích đạt từ 50 phần trăm trở lên được xem là phù hợp trong các nghiên cứu xã hội.
Số nhân tố trích được
SPSS sẽ rút trích số nhân tố dựa trên tiêu chuẩn Eigenvalue lớn hơn 1, nhưng bạn vẫn cần đối chiếu với lý thuyết để đảm bảo số nhân tố hợp lý.
KHI NÀO CẦN LOẠI BIẾN
Một biến quan sát nên bị loại bỏ trong các trường hợp:
Hệ số tải nhân tố thấp
Tải vào hai nhân tố khác nhau
Không phù hợp với nhóm nhân tố theo lý thuyết
Làm giảm tính hội tụ hoặc tính phân biệt của thang đo
Việc loại bỏ biến giúp mô hình trở nên chặt chẽ và đáng tin cậy hơn cho các bước phân tích tiếp theo.
VAI TRÒ CỦA EFA TRONG NGHIÊN CỨU
EFA là bước chuyển đổi dữ liệu quan trọng giúp xác nhận cấu trúc thang đo trước khi tiến hành phân tích hồi quy, phân tích cấu trúc tuyến tính hoặc kiểm định giả thuyết.
Nếu Cronbach’s Alpha giúp đảm bảo độ tin cậy nội tại, thì EFA giúp kiểm tra tính hợp lệ của thang đo bằng cách xác định liệu các nhóm câu hỏi có đại diện đúng cho các khái niệm lý thuyết hay không.
Nhờ đó, EFA đảm bảo mô hình nghiên cứu của bạn được xây dựng trên nền tảng dữ liệu vững chắc, trước khi đi vào những phân tích sâu hơn.
Phân tích nhân tố khám phá EFA là bước quan trọng trong quá trình chuẩn hóa thang đo. Khi bạn hiểu cách đọc kết quả, cách đánh giá hệ số tải và cách quyết định loại hoặc giữ biến quan sát, bạn sẽ chủ động hơn trong việc tinh chỉnh mô hình nghiên cứu.
Một EFA được thực hiện đúng sẽ giúp dữ liệu phản ánh trung thực các khái niệm lý thuyết, tạo nền tảng vững chắc cho việc kiểm định giả thuyết và phân tích sâu hơn trong các chương tiếp theo."
