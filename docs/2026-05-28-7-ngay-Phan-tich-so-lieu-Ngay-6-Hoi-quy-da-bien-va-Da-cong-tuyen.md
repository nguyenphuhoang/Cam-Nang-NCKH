---
tags:
  - nckh
  - pham-thu
author: Phạm Thu
source: Facebook Group Scrape
---
# MINI SERIES | NGÀY 6: HỒI QUY TUYẾN TÍNH ĐA BIẾN VÀ KIỂM TRA ĐA CỘNG TUYẾN

- [ ] **Đã đọc**

**Thông tin bài viết:**
- **Tác giả:** Phạm Thu (Moderator)
- **Series:** 7 ngày tự tin phân tích số liệu
- **Ngày đăng:** 2026-05-28
- **Nguồn:** [Người dùng cung cấp - Facebook Group Scrape]

---

## 📋 NỘI DUNG ĐÃ ĐỊNH DẠNG

Hồi quy đa biến là bước nâng cao giúp đánh giá đồng thời ảnh hưởng của nhiều nhân tố lên một biến phụ thuộc, đồng thời kiểm soát các hiện tượng nhiễu như đa cộng tuyến.

### 1. Hồi quy đa biến là gì?
- Đánh giá ảnh hưởng của **nhiều biến độc lập** lên **một biến phụ thuộc**.
- Giúp hiểu được tác động tương đối của từng yếu tố khi các yếu tố khác được giữ cố định.
- *Ví dụ:* Xem xét chất lượng dịch vụ, giá cả và thương hiệu cùng tác động thế nào đến sự hài lòng.

### 2. Hiện tượng Đa cộng tuyến (Multicollinearity)
- Xảy ra khi các biến độc lập có tương quan quá mạnh với nhau, làm kết quả hồi quy không còn chính xác.
- **Chỉ số kiểm tra:**
    - **VIF (Variance Inflation Factor):** Nên **< 10** (khắt khe hơn là < 2 hoặc 5).
    - **Tolerance:** Nên **> 0.1**.
- Nếu VIF quá cao, cần cân nhắc loại bỏ biến hoặc gộp biến.

### 3. Thao tác trên SPSS
1. **Analyze → Regression → Linear.**
2. **Dependent:** Chọn biến phụ thuộc.
3. **Independent(s):** Chọn tất cả các biến độc lập.
4. **Statistics:** Tích chọn **Collinearity diagnostics** để kiểm tra VIF.

### 4. Đọc và Diễn giải kết quả
- **Beta chuẩn hóa (Standardized Coefficients):** Dùng để so sánh mức độ ảnh hưởng mạnh/yếu giữa các biến độc lập khác nhau (vì đã loại bỏ sự khác biệt về đơn vị đo).
- **Adjusted R² (R² hiệu chỉnh):** Phản ánh chính xác hơn độ phù hợp của mô hình khi có nhiều biến độc lập tham gia.
- **Giá trị p (Sig.):** Phải **< 0.05** để biến đó có ý nghĩa đóng góp vào mô hình.

### 5. Phân tích phần dư (Residuals)
- Kiểm tra xem phần dư có phân phối chuẩn hay không để đảm bảo các giả định của hồi quy được thỏa mãn.

---

## 📄 BẢN GỐC (RAW TEXT)

"MINI SERIES: 7 NGÀY TỰ TIN PHÂN TÍCH SỐ LIỆU
NGÀY 6 – HỒI QUY TUYẾN TÍNH ĐA BIẾN VÀ KIỂM TRA ĐA CỘNG TUYẾN
HỒI QUY ĐA BIẾN LÀ GÌ
Hồi quy tuyến tính đa biến là bước nâng cao từ hồi quy đơn giản, giúp đánh giá đồng thời ảnh hưởng của nhiều biến độc lập đến một biến phụ thuộc. Ví dụ, trong nghiên cứu du lịch, bạn có thể xem chất lượng dịch vụ, giá trị cảm nhận, giá cả và trải nghiệm khách hàng tác động như thế nào đến sự hài lòng. Phương pháp này giúp bạn hiểu được tác động tương đối của từng yếu tố khi kiểm soát các biến còn lại.
MỤC TIÊU CỦA HỒI QUY ĐA BIẾN
Mục tiêu của hồi quy đa biến là xác định biến nào có tác động đáng kể, đánh giá chiều hướng và cường độ tác động của từng biến, đồng thời đảm bảo mô hình ổn định. Nó cũng giúp phát hiện các vấn đề như đa cộng tuyến giữa các biến độc lập, từ đó tối ưu hóa mô hình và đưa ra dự đoán chính xác hơn.
CHUẨN BỊ DỮ LIỆU TRƯỚC KHI CHẠY HỒI QUY ĐA BIẾN
Trước khi chạy, cần kiểm tra các biến độc lập không quá tương quan để tránh đa cộng tuyến. Sử dụng hệ số VIF < 10 và Tolerance > 0,1 là chấp nhận được. Biến phụ thuộc và các biến độc lập phải được xác định rõ ràng, đồng thời các thang đo đã kiểm tra độ tin cậy và tính hợp lệ. Chuẩn bị kỹ dữ liệu giúp kết quả chính xác, dễ diễn giải và đảm bảo giá trị khoa học.
CÁCH CHẠY HỒI QUY ĐA BIẾN TRÊN SPSS
Bạn vào Analyze → Regression → Linear, chọn biến phụ thuộc ở ô Dependent và các biến độc lập ở ô Independent(s). Nhấn OK để SPSS chạy phân tích. Kết quả trả về gồm hệ số B, Beta chuẩn hóa, t, Sig., R² và Adjusted R². Beta chuẩn hóa giúp bạn so sánh mức độ ảnh hưởng giữa các biến độc lập, R² và Adjusted R² cho biết khả năng giải thích biến thiên của mô hình.
ĐỌC VÀ DIỄN GIẢI KẾT QUẢ
Hệ số B và Beta chuẩn hóa cho biết tác động của từng biến độc lập khi giữ các biến khác không đổi. Giá trị p (Sig.) < 0,05 chứng tỏ biến có ảnh hưởng đáng kể. R² cho biết tổng mức độ giải thích, Adjusted R² điều chỉnh khi có nhiều biến độc lập, giúp mô hình phản ánh chính xác hơn. Nếu VIF > 10, cần xem xét loại bớt biến hoặc dùng phương pháp hồi quy khác để tránh đa cộng tuyến. Phân tích phần dư giúp kiểm tra tính phù hợp của mô hình với dữ liệu thực tế.
LƯU Ý KHI CHẠY HỒI QUY ĐA BIẾN
Không thêm quá nhiều biến độc lập không cần thiết, tránh kết quả không ổn định. Kiểm tra phân phối phần dư để đảm bảo phân phối chuẩn, không có xu hướng đặc biệt. Kết quả hồi quy đa biến giúp bạn hiểu rõ mối quan hệ giữa các biến và phân tích tác động tương đối, từ đó đưa ra kết luận có cơ sở học thuật.
Ngày thứ sáu kết thúc khi bạn đã nắm được hồi quy đa biến, biết cách kiểm tra đa cộng tuyến, đọc và diễn giải kết quả chính xác. Đây là bước quan trọng để viết phần kết quả báo cáo hoặc bảo vệ khóa luận tự tin."
