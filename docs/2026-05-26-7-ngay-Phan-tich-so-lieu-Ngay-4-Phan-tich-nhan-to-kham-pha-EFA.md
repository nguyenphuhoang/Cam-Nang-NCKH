---
tags:
  - nckh
  - pham-thu
author: Phạm Thu
source: Facebook Group Scrape
---
# MINI SERIES | NGÀY 4: PHÂN TÍCH NHÂN TỐ KHÁM PHÁ (EFA) VÀ ĐỌC KẾT QUẢ

- [ ] **Đã đọc**

**Thông tin bài viết:**
- **Tác giả:** Phạm Thu (Moderator)
- **Series:** 7 ngày tự tin phân tích số liệu
- **Ngày đăng:** 2026-05-26
- **Nguồn:** [Người dùng cung cấp - Facebook Group Scrape]

---

## 📋 NỘI DUNG ĐÃ ĐỊNH DẠNG

Sau khi kiểm tra độ tin cậy bằng Cronbach's Alpha, EFA là bước tiếp theo để xác định giá trị hợp lệ của thang đo, đảm bảo các câu hỏi thực sự phản ánh đúng cấu trúc nhân tố lý thuyết.

### 1. Tại sao cần dùng EFA?
- Xác định xem các câu hỏi có nhóm đúng theo các khái niệm lý thuyết hay không.
- Loại bỏ các biến quan sát "lệch hướng" hoặc không có đóng góp ý nghĩa vào nhân tố.
- Tinh chỉnh mô hình nghiên cứu trước khi thực hiện các phân tích sâu hơn.

### 2. Điều kiện thực hiện EFA
Cần kiểm tra 2 chỉ số quan trọng trên SPSS:
- **Hệ số KMO (Kaiser-Meyer-Olkin):** Đo mức độ tương quan giữa các biến. 
    - $\geq 0.8$: Rất tốt.
    - $0.7 - 0.8$: Phù hợp.
    - $0.6 - 0.7$: Chấp nhận được.
    - $< 0.5$: Không đạt.
- **Kiểm định Bartlett:** Phải có giá trị **p < 0.05** để xác nhận dữ liệu có tương quan đủ mạnh.

### 3. Thao tác trên SPSS
1. **Analyze → Dimension Reduction → Factor.**
2. Chọn phương pháp trích: **Principal Component Analysis**.
3. Phép xoay: **Varimax**.
4. Tiêu chuẩn trích: **Eigenvalue > 1**.
5. Hiển thị: **Factor Loading**.

### 4. Đọc và Diễn giải kết quả
- **Hệ số tải nhân tố (Factor Loading):** Phản ánh mức độ đại diện của câu hỏi đối với nhân tố. 
    - $\geq 0.5$: Đạt yêu cầu.
    - $0.4 - 0.5$: Cân nhắc.
    - $< 0.4$: Nên loại bỏ.
- **Tổng phương sai trích (Total Variance Explained):** Nên đạt từ **50% trở lên**.
- **Số nhân tố trích được:** Dựa trên Eigenvalue > 1 và đối chiếu với khung lý thuyết ban đầu.

### 5. Lợi ích của EFA
Nếu Cronbach’s Alpha kiểm tra **độ tin cậy**, thì EFA kiểm tra **giá trị hợp lệ** của thang đo. Bước này giúp bạn yên tâm rằng mô hình nghiên cứu được xây dựng trên một nền tảng dữ liệu thực tế vững chắc.

---

## 📄 BẢN GỐC (RAW TEXT)

"MINI SERIES: 7 NGÀY TỰ TIN PHÂN TÍCH SỐ LIỆU
NGÀY 4 - PHÂN TÍCH NHÂN TỐ KHÁM PHÁ (EFA) VÀ ĐỌC KẾT QUẢ
1. EFA LÀ GÌ VÀ TẠI SAO CẦN DÙNG
Sau khi thang đo của bạn đã được kiểm tra độ tin cậy bằng Cronbach’s Alpha, bước tiếp theo là phân tích nhân tố khám phá (Exploratory Factor Analysis – EFA). EFA là công cụ giúp bạn xác định xem các câu hỏi trong bảng khảo sát có thực sự nhóm đúng theo các khái niệm lý thuyết hay không.
Nói đơn giản, EFA giúp bạn trả lời câu hỏi: liệu các câu hỏi đo cùng một biến có thực sự đi cùng nhau hay không, và có biến nào lệch hướng cần loại bỏ hay điều chỉnh. Đây là bước quan trọng để đảm bảo mô hình nghiên cứu của bạn phản ánh đúng bản chất các biến.
2. MỤC TIÊU CỦA EFA
EFA có ba mục tiêu chính:
Xác định cấu trúc nhân tố tiềm ẩn trong thang đo, xem các biến quan sát có nhóm lại thành những nhân tố như lý thuyết hay không.
Kiểm tra mức độ đại diện của từng câu hỏi đối với nhân tố mình thuộc về.
Loại bỏ những câu hỏi không phù hợp, có tải thấp hoặc tải vào nhiều nhân tố, giúp thang đo trở nên chính xác và nhất quán hơn.
Khi hoàn tất EFA, bạn sẽ biết chắc rằng các câu hỏi trong thang đo phản ánh đúng khái niệm và sẵn sàng đưa vào các phân tích tiếp theo.
3. ĐIỀU KIỆN THỰC HIỆN EFA
Trước khi chạy EFA trên SPSS, bạn cần kiểm tra hai điều kiện quan trọng:
Hệ số KMO (Kaiser-Meyer-Olkin): đo mức độ tương quan giữa các biến. Giá trị KMO từ 0,8 trở lên là rất tốt; 0,7–0,8 là phù hợp; 0,6–0,7 chấp nhận được; dưới 0,5 thì không đủ điều kiện chạy EFA.
Kiểm định Bartlett: giá trị p phải < 0,05 để xác nhận các biến có tương quan đủ mạnh cho phân tích nhân tố.
Nếu cả hai điều kiện đạt yêu cầu, bạn có thể thực hiện EFA một cách an toàn.
4. CÁCH CHẠY EFA TRÊN SPSS
Các bước cơ bản trên SPSS như sau:
Chọn Analyze → Dimension Reduction → Factor.
Chọn tất cả các biến quan sát cần phân tích.
Chọn phương pháp trích nhân tố là Principal Component Analysis và phép xoay Varimax.
Chọn trích nhân tố theo tiêu chuẩn Eigenvalue > 1 và hiển thị Factor Loading.
Nhấn OK để chạy EFA.
Kết quả SPSS sẽ trả về bảng hiển thị ma trận tải nhân tố và tổng phương sai trích, giúp bạn đánh giá cấu trúc thang đo.
5. ĐỌC VÀ DIỄN GIẢI KẾT QUẢ EFA
Khi nhận kết quả EFA, bạn cần tập trung vào ba điểm chính:
Hệ số tải nhân tố (Factor Loading): phản ánh mức độ câu hỏi đại diện cho nhân tố. Giá trị ≥ 0,5 là đạt, 0,4–0,5 cân nhắc, dưới 0,4 nên loại bỏ.
Tổng phương sai trích (Total Variance Explained): cho biết các nhân tố rút trích giải thích bao nhiêu phần trăm biến thiên của dữ liệu. Trong nghiên cứu xã hội, tổng phương sai ≥ 50% là chấp nhận được.
Số nhân tố trích được: SPSS sẽ rút trích dựa trên Eigenvalue > 1. Bạn nên so sánh với lý thuyết để đảm bảo số nhân tố hợp lý.
Những biến quan sát có tải thấp, hoặc tải vào nhiều nhân tố khác nhau, cần được loại bỏ hoặc điều chỉnh. Điều này giúp thang đo trở nên gọn gàng và chính xác hơn.
6. LỢI ÍCH CỦA EFA
EFA giúp tinh chỉnh thang đo trước khi phân tích hồi quy hoặc mô hình cấu trúc. Nếu Cronbach’s Alpha kiểm tra độ tin cậy, thì EFA kiểm tra giá trị hợp lệ của thang đo, xác nhận rằng các câu hỏi thực sự phản ánh đúng khái niệm lý thuyết. Nhờ đó, bạn yên tâm rằng kết quả phân tích sẽ đáng tin cậy và phản ánh đúng dữ liệu thực tế.
Ngày thứ tư kết thúc khi bạn đã nắm được EFA là gì, mục đích sử dụng, cách thực hiện và cách đọc kết quả. Khi EFA hoàn tất và thang đo được xác nhận hợp lệ, bạn đã sẵn sàng để tiến hành các phân tích sâu hơn như hồi quy, kiểm định giả thuyết, và trình bày dữ liệu trong báo cáo hoặc bảo vệ khóa luận. Đây là bước quan trọng giúp bạn tự tin hơn trong toàn bộ quá trình phân tích số liệu."
