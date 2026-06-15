---
tags:
  - nckh
  - pham-thu
author: Phạm Thu
source: Facebook Group Scrape
---
# KHI MÔ HÌNH SEM GẶP CỘNG TUYẾN NHƯNG AMOS KHÔNG BÁO CÁO

- [ ] **Đã đọc**

**Thông tin bài viết:**
- **Tác giả:** Phạm Thu (Moderator)
- **Ngày đăng:** 2026-06-17 (Ước tính)
- **Nguồn:** [Người dùng cung cấp - Facebook Group Scrape]

---

## 📋 NỘI DUNG ĐÃ ĐỊNH DẠNG

AMOS không tự động cảnh báo cộng tuyến (Multicollinearity). Mô hình có thể có các chỉ số Fit (CFI, RMSEA...) rất tốt nhưng các hệ số hồi quy lại bị sai lệch và không đáng tin cậy.

### 1. Tại sao AMOS không báo lỗi?
- SEM được thiết kế cho những người đã làm sạch dữ liệu và kiểm tra các giả định trước khi đưa vào mô hình. 
- Cộng tuyến không làm sai lệch các giá trị dự báo (Predicted values) nên chỉ số Fit vẫn tốt, nhưng nó làm sai lệch các hệ số ước lượng (Estimated coefficients).

### 2. Dấu hiệu nhận biết cộng tuyến trong SEM
- **Hệ số tương quan quá cao:** $r > 0.85$ giữa các biến quan sát hoặc $r > 0.9$ giữa các biến tiềm ẩn.
- **Sai số chuẩn (SE) bất thường:** Cột SE trong output có giá trị rất lớn so với các hệ số khác.
- **Hệ số hồi quy bất hợp lý:** Standardized weights $> 1$ hoặc $< -1$; tác động ngược chiều so với lý thuyết hoặc có độ lớn quá mức thực tế.
- **Tính bất ổn định:** Mô hình thay đổi mạnh khi loại bỏ/thêm vào một vài quan sát hoặc item.

### 3. Cách phát hiện và xử lý
- **Kiểm tra trước trong SPSS:** Chạy hồi quy đơn giản để xem chỉ số **VIF**. Nếu $VIF > 10$ (hoặc $> 5$ theo tiêu chuẩn khắt khe), bạn có vấn đề cộng tuyến.
- **Xem xét ma trận tương quan:** Kiểm tra AVE của các construct. Nếu AVE thấp ($< 0.5$), có thể do các items dư thừa tạo ra cộng tuyến.
- **Vấn đề lý thuyết:** Đôi khi cộng tuyến phản ánh việc bạn cố tình tách một khái niệm thành hai biến tiềm ẩn riêng biệt một cách khiên cưỡng (vd: tách Động lực nội tại và Động lực bên trong).

### 💡 Lời khuyên
Đừng sử dụng AMOS như một "chiếc hộp đen". Chỉ số Fit đẹp không bảo chứng cho một mô hình đúng đắn nếu các giả định thống kê bị vi phạm. Trước khi chạy SEM, hãy đảm bảo dữ liệu sạch và đã kiểm tra cộng tuyến một cách chủ động.

---

## 📄 BẢN GỐC (RAW TEXT)

"KHI MÔ HÌNH SEM GẶP CỘNG TUYẾN NHƯNG AMOS KHÔNG BÁO CÁO
Có một tình huống mà nhiều sinh viên làm SEM gặp phải nhưng ít ai nhận ra: mô hình có vấn đề nghiêm trọng về cộng tuyến (multicollinearity), nhưng AMOS chạy ngon lành, các chỉ số fit tốt đẹp, và không có một cảnh báo nào. Bạn vui vẻ báo cáo kết quả. Giáo viên hỏi: Em có kiểm tra cộng tuyến chưa? Bạn trả lời: Dạ có, AMOS không báo lỗi gì. Và đó là lúc vấn đề bắt đầu.
TẠI SAO AMOS KHÔNG BÁO CÁO CỘNG TUYẾN?
AMOS, cũng như hầu hết các phần mềm SEM khác, không tự động kiểm tra và báo cáo cộng tuyến giống như SPSS làm trong hồi quy. AMOS mặc định rằng bạn đã xử lý vấn đề này trước khi đưa dữ liệu vào. Nếu bạn không làm, mô hình vẫn chạy, kết quả vẫn ra, nhưng những con số đó có thể hoàn toàn vô nghĩa.
Đây không phải bug của phần mềm. Đây là thiết kế có chủ đích. SEM được tạo ra cho những người đã hiểu rõ dữ liệu của mình, đã làm sạch dữ liệu, đã kiểm tra các giả định cần thiết. Phần lớn sinh viên sử dụng SEM như một black box thần kỳ. Họ đưa dữ liệu vào, vẽ mô hình, click Run, nhìn các chỉ số fit, và nếu CFI > 0.9, RMSEA < 0.08 thì xong. Họ không biết rằng đằng sau những con số đẹp đó có thể là một mớ hỗn độn thống kê.
CỘNG TUYẾN TRONG SEM NGUY HIỂM HƠN HỒI QUY THÔNG THƯỜNG
Trong hồi quy, bạn có VIF để kiểm tra. SPSS sẽ báo cho bạn biết nếu VIF cao. Nhưng trong SEM, mọi thứ phức tạp hơn vì bạn đang làm việc với cả biến tiềm ẩn và mô hình cấu trúc phức tạp. Cộng tuyến có thể xuất hiện ở nhiều mức độ: giữa các biến quan sát trong cùng một nhân tố, giữa các biến tiềm ẩn với nhau, hoặc do cách thiết lập mô hình tạo ra sự dư thừa thông tin.
DẤU HIỆU NHẬN BIẾT CỘNG TUYẾN
Hệ số tương quan quá cao. Nếu hai biến quan sát có r > 0.85, đó là cờ đỏ. Nếu hai biến tiềm ẩn có tương quan > 0.9, đó là cờ đỏ lớn hơn. AMOS không tự động cảnh báo bạn về điều này.
Sai số chuẩn bất thường lớn. Khi nhìn vào output và thấy một số hệ số hồi quy có SE rất lớn so với các hệ số khác, đó có thể là do cộng tuyến. Nhưng nhiều sinh viên không bao giờ nhìn vào cột SE, chỉ quan tâm đến giá trị p.
Hệ số hồi quy bất hợp lý. Bạn kỳ vọng một biến có tác động dương nhưng kết quả ra âm, hoặc độ lớn của hệ số quá lớn, vượt quá những gì có ý nghĩa thực tế. Đây thường là hậu quả của cộng tuyến làm lệch các ước lượng.
Ma trận tương quan giữa biến tiềm ẩn cao. Nếu hai construct có tương quan 0.95, tại sao lại tách chúng thành hai construct riêng? Đó không phải là hai khái niệm khác nhau, mà là hai cách đo cùng một khái niệm.
VẤN ĐỀ NGHIÊM TRỌNG: MÔ HÌNH CÓ CỘNG TUYẾN VẪN CÓ CHỈ SỐ FIT TỐT
Điều mỉa mai là trong nhiều trường hợp, mô hình có cộng tuyến vẫn có thể có các chỉ số fit tốt. CFI cao, RMSEA thấp, TLI đạt yêu cầu. Mọi thứ trông hoàn hảo. Nhưng đó chỉ là ảo tưởng. Các chỉ số fit đo lường mức độ phù hợp của mô hình với dữ liệu, không đo lường xem dữ liệu có vi phạm các giả định thống kê hay không.
Mô hình có cộng tuyến vẫn có thể fit tốt vì cộng tuyến không làm sai lệch các predicted values. Nó làm sai lệch các estimated coefficients. Nghĩa là mô hình vẫn có thể dự đoán tốt, nhưng các hệ số bạn báo cáo - những con số mà bạn sử dụng để kết luận về mối quan hệ giữa các biến - là không đáng tin cậy.
CÁCH PHÁT HIỆN CỘNG TUYẾN TRONG SEM
Kiểm tra trước khi chạy SEM. Sử dụng SPSS để chạy hồi quy đơn giản với các biến độc lập và kiểm tra VIF. Nếu VIF > 10 (một số tài liệu gợi ý > 5), bạn có vấn đề cộng tuyến cần xử lý.
Xem xét ma trận tương quan. AMOS có thể xuất ra ma trận này. Nhìn vào các giá trị tương quan. Nếu thấy bất kỳ cặp biến nào có r > 0.85, hãy cân nhắc xem có cần cả hai biến không, hoặc có nên gộp chúng lại không.
Kiểm tra standardized regression weights. Nếu thấy bất kỳ giá trị nào > 1 hoặc < -1, đó gần như chắc chắn là do cộng tuyến. Trong điều kiện bình thường, standardized coefficients không nên vượt quá phạm vi -1 đến 1.
Sử dụng Average Variance Extracted (AVE). AVE đo lường xem một construct giải thích được bao nhiêu phần trăm variance của các indicators. Nếu AVE thấp (< 0.5), có thể là do các items không thực sự đo cùng một khái niệm, hoặc có quá nhiều item dư thừa tạo ra cộng tuyến.
Kiểm tra tính ổn định. Khi loại bỏ một item và toàn bộ mô hình thay đổi đáng kể, đó là dấu hiệu của sự bất ổn định, thường do cộng tuyến.
VẤN ĐỀ LÝ THUYẾT SÂU XA
Cộng tuyến không chỉ là vấn đề kỹ thuật thống kê. Nó còn phản ánh vấn đề lý thuyết sâu xa hơn. Nếu hai biến trong mô hình có tương quan quá cao, có thể bạn đang cố gắng tách một khái niệm thành hai một cách giả tạo. Ví dụ, tách internal motivation và intrinsic motivation thành hai construct riêng khi trong thực tế hai khái niệm này rất gần nhau.
Nhiều sinh viên gặp cộng tuyến vì họ sử dụng quá nhiều biến trong mô hình, nghĩ rằng mô hình càng phức tạp thì càng học thuật. Nhưng thực tế ngược lại. Một mô hình tốt là mô hình đơn giản nhất có thể giải thích được hiện tượng.
KÍCH THƯỚC MẪU VÀ CỘNG TUYẾN
Với mẫu nhỏ, các ước lượng trong SEM rất không ổn định. Cộng tuyến làm tình trạng này tồi tệ hơn nhiều. Nhưng nhiều sinh viên chạy SEM với n = 150, 120, thậm chí 100. Họ nghe rằng SEM cần ít nhất 100 cases nên nghĩ mình đủ. Họ không biết rằng con số 100 chỉ là mức tối thiểu tuyệt đối trong điều kiện lý tưởng. Trong thực tế, bạn cần nhiều hơn thế, đặc biệt nếu mô hình phức tạp.
Khi có cộng tuyến kết hợp với mẫu nhỏ, những gì bạn thấy trong AMOS output về cơ bản là noise. Các hệ số có thể thay đổi mạnh chỉ vì bạn thêm hoặc bớt vài cases. Nhưng AMOS vẫn cho bạn kết quả đẹp đẽ, với các con số chính xác đến 3 chữ số thập phân, tạo ảo giác về sự chính xác.
CÂU TRẢ LỜI ĐÚNG
Khi giáo viên hỏi Em có kiểm tra cộng tuyến chưa, câu trả lời đúng không phải là Dạ AMOS không báo lỗi. Câu trả lời đúng là: Dạ em đã kiểm tra VIF trong SPSS trước khi chạy SEM, đã xem xét ma trận tương quan, đã kiểm tra AVE của các construct, và đã đảm bảo không có vấn đề cộng tuyến đáng kể.
Nếu bạn không thể nói câu đó, thì bạn chưa làm đủ. Và kết quả SEM của bạn, dù trông đẹp đến đâu, vẫn là questionable.
KẾT LUẬN
SEM không phải là magic. Nó không biến dữ liệu tồi thành insights tốt. Nó chỉ là một công cụ, và như mọi công cụ phức tạp khác, nó có thể được sử dụng đúng hoặc sai. AMOS giả định rằng người sử dụng biết mình đang làm gì. Nếu bạn không biết, chúng vẫn cho bạn output, nhưng output đó có ý nghĩa hay không là câu chuyện khác. Lần tới khi bạn chạy AMOS và thấy tất cả chỉ số fit đều xanh, đừng vội mừng. Hãy tự hỏi: Mình đã kiểm tra cộng tuyến chưa?"
