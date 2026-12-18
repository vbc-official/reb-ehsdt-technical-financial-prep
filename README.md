# Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-ehsdt-technical-financial-prep` | **Giấy phép:** MIT

Hướng dẫn biên soạn, hoàn thiện, kiểm tra chéo và nộp Hồ sơ dự thầu điện tử (E-HSDT) trên Hệ thống mạng đấu thầu quốc gia bao gồm Webform năng lực, Đề xuất kỹ thuật, Biện pháp thi công và Đề xuất tài chính.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi nhà thầu chính thức triển khai lập E-HSDT cho gói thầu xây lắp, hàng hóa hoặc dịch vụ sau khi đã phân tích E-HSMT.
- Khi cần chuẩn hóa hồ sơ nhân sự, thiết bị, hợp đồng tương tự và thuyết minh biện pháp thi công đạt điểm kỹ thuật cao.
- Khi cần rà soát lại toàn bộ E-HSDT trước giờ đóng thầu để loại bỏ sai sót kỹ thuật và lỗi số học.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-ehsdt-technical-financial-prep` để thực hiện: Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Đấu thầu số 22/2023/QH15 và Nghị định 24/2024/NĐ-CP.
- Thông tư 06/2024/TT-BKHĐT (hướng dẫn lập E-HSDT qua Webform và tệp tin đính kèm).
- Quy định về bảo lãnh dự thầu điện tử (e-Guarantee) và ký số nộp thầu trên muasamcong.mpi.gov.vn.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Ma trận tuân thủ E-HSMT** | Bảng kiểm các tiêu chí bắt buộc và thang điểm kỹ thuật đã trích xuất từ E-HSMT. |
| **Hồ sơ năng lực gốc của nhà thầu** | BCTC 3 năm, xác nhận hoàn thành nghĩa vụ thuế, hợp đồng tương tự + biên bản nghiệm thu/thanh lý, bằng cấp chứng chỉ nhân sự, giấy tờ thiết bị. |
| **Tài liệu đề xuất kỹ thuật & bảng giá** | Biện pháp tổ chức thi công, tiến độ thi công, sơ đồ tổ chức công trường, thông số kỹ thuật hàng hóa (catalogue) và bảng chiết tính giá dự thầu. |
| **Bảo lãnh dự thầu / Cam kết tín dụng** | Thư bảo lãnh dự thầu (bản điện tử hoặc bản scan kèm bản gốc nộp theo quy định) và cam kết cung cấp tín dụng ngân hàng (nếu E-HSMT yêu cầu). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Ma trận tuân thủ E-HSMT": "<Bảng kiểm các tiêu chí bắt buộc và thang điểm kỹ>",
  "Hồ sơ năng lực gốc của nhà thầu": "<BCTC 3 năm, xác nhận hoàn thành nghĩa vụ thuế, h>",
  "Tài liệu đề xuất kỹ thuật & bảng giá": "<Biện pháp tổ chức thi công, tiến độ thi công, sơ>",
  "Bảo lãnh dự thầu / Cam kết tín dụng": "<Thư bảo lãnh dự thầu (bản điện tử hoặc bản scan >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chuẩn bị và kiểm tra tính hợp lệ của Bảo đảm dự thầu & Tư cách hợp lệ
  - Phát hành Bảo lãnh dự thầu đúng tên Bên mời thầu, đúng tên/mã gói thầu, đúng số tiền, đúng thời hạn hiệu lực (>= hiệu lực E-HSDT + 30 ngày) và có điều khoản thanh toán vô điều kiện.
  - Kiểm tra Đơn dự thầu trên Webform: đảm bảo không có điều kiện ràng buộc làm sai lệch bản chất mời thầu.

### Bước 2: Nhập liệu Webform Năng lực kinh nghiệm và đính kèm chứng minh
  - Kê khai chính xác từng Hợp đồng tương tự, Nhân sự chủ chốt và Thiết bị thi công lên Webform; đảm bảo nhân sự không bị trùng lịch huy động ở gói thầu khác đang thực hiện.
  - Đính kèm file scan rõ nét, đầy đủ (Hợp đồng, Biên bản nghiệm thu hoàn thành, Hóa đơn/Thanh lý; Bằng cấp, Chứng chỉ hành nghề, Hợp đồng lao động/BHXH).

### Bước 3: Biên soạn Đề xuất kỹ thuật bám sát thang điểm E-HSMT
  - Viết Thuyết minh biện pháp thi công chi tiết cho từng hạng mục chính, kết hợp sơ đồ mặt bằng tổ chức công trường, tiến độ thi công (Gantt Chart) và biểu đồ huy động nhân lực/máy móc.
  - Trình bày rõ kế hoạch Quản lý chất lượng (QA/QC), An toàn lao động (HSE), Vệ sinh môi trường, PCCC và tiến độ bảo hành đúng yêu cầu E-HSMT.

### Bước 4: Lập Đề xuất tài chính và kiểm tra lỗi số học / giảm giá
  - Nhập đơn giá dự thầu vào bảng giá tổng hợp trên Webform, kiểm tra đơn vị tính và khối lượng khớp tuyệt đối với E-HSMT.
  - Nếu có Thư giảm giá, kiểm tra cách tính giảm giá (giảm theo tỷ lệ % đồng đều hay giảm trực tiếp bằng số tiền) và điền đúng ô quy định trên Webform.

### Bước 5: Rà soát chéo 48h trước đóng thầu và ký số nộp E-HSDT
  - Kiểm tra chéo 100% đầu mục theo Ma trận tuân thủ, đảm bảo không có file đính kèm bị lỗi font, thiếu trang hoặc không mở được.
  - Thực hiện ký số và nộp E-HSDT trên Hệ thống trước thời điểm đóng thầu tối thiểu 4-6 giờ để dự phòng sự cố mạng hoặc nghẽn hệ thống.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Giá dự thầu sau giảm giá = Tổng giá dự thầu trước giảm giá x (1 - Tỷ lệ giảm giá %), đảm bảo không vượt giá gói thầu được duyệt.
- Với gói thầu 1 giai đoạn 2 túi hồ sơ: Không được để lộ thông tin về giá dự thầu trong túi Hồ sơ đề xuất kỹ thuật (E-HSĐXKT), nếu không sẽ bị loại trực tiếp.
- Thời điểm nộp E-HSDT hợp lệ được tính theo đồng hồ máy chủ của Hệ thống mạng đấu thầu quốc gia tại thời điểm hoàn tất ký nộp thành công.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Kê khai nhân sự chủ chốt hoặc thiết bị chủ yếu đang bị trùng thời gian huy động với một gói thầu khác đã trúng thầu nhưng chưa hoàn thành.
- [!] Nộp bản scan Hợp đồng tương tự nhưng thiếu Biên bản nghiệm thu hoàn thành hoặc Giấy xác nhận của Chủ đầu tư chứng minh giá trị đã thực hiện.
- [!] Nộp thầu sát giờ đóng thầu (còn 15-30 phút) dẫn đến lỗi truyền tải file dung lượng lớn hoặc lỗi chữ ký số và không kịp xử lý.

### Checklist đầu ra bắt buộc
- [ ] Bộ E-HSDT hoàn chỉnh trên Webform và các tệp đính kèm được đặt tên khoa học.
- [ ] Hồ sơ Đề xuất kỹ thuật (Thuyết minh BPTC, Tiến độ, QA/QC, HSE, Bảo hành).
- [ ] Bảng tính giá dự thầu nội bộ (Cost Sheet) và Đề xuất tài chính khớp Webform.
- [ ] Checklist rà soát trước khi bấm nút Nộp E-HSDT (Pre-submission QA Checklist).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-ehsdt-technical-financial-prep.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-ehsdt-technical-financial-prep` (Windows) hoặc `~/.gemini/config/plugins/reb-ehsdt-technical-financial-prep` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-ehsdt-technical-financial-prep/` vào `.agents/skills/reb-ehsdt-technical-financial-prep` hoặc `.claude/skills/reb-ehsdt-technical-financial-prep`.

### Cấu trúc tệp trong Repository
```text
reb-ehsdt-technical-financial-prep/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-ehsdt-technical-financial-prep/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
