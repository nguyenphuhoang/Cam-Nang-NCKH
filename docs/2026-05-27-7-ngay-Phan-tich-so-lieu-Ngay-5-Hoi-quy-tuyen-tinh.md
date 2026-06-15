---
tags:
  - nckh
  - pham-thu
author: Phạm Thu
source: Facebook Group Scrape
---
# MINI SERIES | NGÀY 5: HỒI QUY TUYẾN TÍNH ĐƠN GIẢN VÀ CÁCH ĐỌC KẾT QUẢ

- [ ] **Đã đọc**

**Thông tin bài viết:**
- **Tác giả:** Phạm Thu (Moderator)
- **Series:** 7 ngày tự tin phân tích số liệu
- **Ngày đăng:** 2026-05-27
- **Nguồn:** [Người dùng cung cấp - Facebook Group Scrape]

---

## 📋 NỘI DUNG ĐÃ ĐỊNH DẠNG

Hồi quy tuyến tính là phương pháp then chốt để xác định và đo lường mối quan hệ tác động giữa các biến độc lập và biến phụ thuộc trong mô hình nghiên cứu.

### 1. Hồi quy tuyến tính là gì?
- Là phương pháp xác định mức độ ảnh hưởng của biến độc lập (X) lên biến phụ thuộc (Y).
- **Hồi quy đơn biến:** 1 biến độc lập tác động lên 1 biến phụ thuộc.
- **Hồi quy đa biến:** Nhiều biến độc lập cùng tác động lên 1 biến phụ thuộc.

### 2. Điều kiện trước khi chạy hồi quy
- Dữ liệu đã được làm sạch và chuẩn hóa (Ngày 2).
- Thang đo đã đạt độ tin cậy và giá trị hợp lệ (Cronbach’s Alpha & EFA).
- Xác định rõ vai trò của từng biến trong mô hình.

### 3. Thao tác trên SPSS
1. **Analyze → Regression → Linear.**
2. Đưa biến phụ thuộc vào ô **Dependent**.
3. Đưa các biến độc lập vào ô **Independent(s)**.
4. Nhấn OK để thực hiện phân tích.

### 4. Đọc và Diễn giải kết quả
Cần tập trung vào 3 chỉ số cốt lõi:
- **Hệ số R² (R-Square):** Độ giải thích của mô hình. (Ví dụ: $R^2 = 0.6$ nghĩa là các biến độc lập giải thích được 60% sự biến thiên của biến phụ thuộc).
- **Giá trị p (Sig.):** Mức ý nghĩa thống kê. Phải **< 0.05** để mối quan hệ có ý nghĩa.
- **Hệ số hồi quy (Beta):**
    - Hệ số dương (+): Tác động thuận chiều.
    - Hệ số âm (-): Tác động nghịch chiều.

### 5. Lưu ý quan trọng
- **Đa cộng tuyến:** Kiểm tra mối tương quan giữa các biến độc lập để tránh kết quả bị sai lệch (thường xem chỉ số VIF).
- **Sự phù hợp:** Luôn đảm bảo thang đo đã chuẩn chỉnh trước khi chạy hồi quy để tránh hiện tượng "rác vào, rác ra" (Garbage In, Garbage Out).

---

## 📄 BẢN GỐC (RAW TEXT)

"MINI SERIES: 7 NGÀY TỰ TIN PHÂN TÍCH SỐ LIỆU
NGÀY 5 - HỒI QUY TUYẾN TÍNH ĐƠN GIẢN VÀ CÁCH ĐỌC KẾT QUẢ
1. HỒI QUY TUYẾN TÍNH LÀ GÌ
Hồi quy tuyến tính là phương pháp giúp bạn xác định mối quan hệ giữa một hoặc nhiều biến độc lập và biến phụ thuộc. Trong nghiên cứu sinh viên, ví dụ điển hình là kiểm tra xem chất lượng dịch vụ, giá trị cảm nhận có ảnh hưởng đến sự hài lòng hay ý định quay lại của khách du lịch hay không.
Nếu bạn chỉ quan tâm đến mối quan hệ giữa một biến độc lập và một biến phụ thuộc, đó là hồi quy tuyến tính đơn giản. Nếu có nhiều biến độc lập, đó là hồi quy tuyến tính đa biến.
2. CHUẨN BỊ DỮ LIỆU TRƯỚC KHI HỒI QUY
Trước khi chạy hồi quy, bạn cần chắc chắn rằng:
Dữ liệu đã được làm sạch và chuẩn hóa (như đã hướng dẫn ở Ngày 2).
Biến phụ thuộc và biến độc lập được xác định rõ ràng.
Các biến đã được kiểm tra độ tin cậy và tính hợp lệ (Cronbach’s Alpha và EFA).
Khi chuẩn bị tốt, kết quả hồi quy sẽ phản ánh đúng mối quan hệ thực tế giữa các biến và giúp bạn diễn giải dễ dàng.
3. CÁCH CHẠY HỒI QUY TUYẾN TÍNH TRÊN SPSS
Các bước cơ bản để chạy hồi quy tuyến tính như sau:
Chọn Analyze → Regression → Linear.
Chọn biến phụ thuộc vào ô Dependent.
Chọn một hoặc nhiều biến độc lập vào ô Independent(s).
Nhấn OK để SPSS chạy phân tích.
SPSS sẽ trả về bảng kết quả gồm các thông tin quan trọng: hệ số hồi quy, giá trị t, p-value và hệ số R².
4. ĐỌC VÀ DIỄN GIẢI KẾT QUẢ
Khi nhận kết quả hồi quy, bạn cần tập trung vào các điểm chính sau:
Hệ số hồi quy (B hoặc Beta): cho biết mức độ ảnh hưởng của biến độc lập đến biến phụ thuộc. Giá trị dương có nghĩa biến độc lập tác động tích cực, giá trị âm là tác động tiêu cực.
Giá trị p (Sig.): xác định mức độ ý nghĩa thống kê. Nếu p < 0,05, mối quan hệ giữa biến độc lập và biến phụ thuộc là có ý nghĩa.
Hệ số R²: cho biết biến độc lập giải thích được bao nhiêu phần trăm biến thiên của biến phụ thuộc. Ví dụ, R² = 0,6 có nghĩa biến độc lập giải thích 60% biến thiên của biến phụ thuộc.
Những kết quả này giúp bạn trả lời câu hỏi nghiên cứu và viết phần kết quả trong báo cáo một cách rõ ràng, có cơ sở khoa học.
5. LƯU Ý KHI CHẠY HỒI QUY
Không chạy hồi quy nếu dữ liệu chưa được làm sạch hoặc biến chưa đáng tin cậy.
Kiểm tra mối tương quan giữa các biến độc lập để tránh đa cộng tuyến, vì điều này làm kết quả không ổn định.
Nếu biến độc lập nhiều, bạn nên tách mô hình hoặc dùng hồi quy đa biến để kết quả chính xác hơn.
Ngày thứ năm kết thúc khi bạn hiểu hồi quy tuyến tính là gì, biết cách chạy trên SPSS và đọc kết quả một cách chính xác. Đây là bước quan trọng để từ dữ liệu thô chuyển sang kết quả phân tích thực sự, giúp bạn viết phần kết quả trong báo cáo hoặc bảo vệ khóa luận tự tin hơn. Khi nắm vững hồi quy, bạn đã có khả năng xác định rõ mối quan hệ giữa các biến và đưa ra kết luận có cơ sở học thuật."
