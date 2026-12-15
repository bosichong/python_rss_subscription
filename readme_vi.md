# Trình đọc RSS bằng Python

> Phiên bản: 1.0.0

Trình đọc thư mục RSS (Giao diện đồ họa) viết bằng Python với mô-đun feedparser.

**Tiếng Việt**(tài liệu này) | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Tính năng

- Đăng ký nhiều nguồn RSS
- Lấy bài viết song song để tăng hiệu quả
- Hiển thị thời gian tương đối (ví dụ: "3 ngày trước", "2 giờ trước")
- Hỗ trợ nhiều định dạng thời gian (RFC 2822, ISO 8601, v.v.)
- Giao diện đồ họa (GUI), thêm/xóa nguồn, làm mới khi cần
- Bộ nhớ đệm cục bộ kết quả lấy, thời gian bộ nhớ đệm cấu hình được (1/2/3/5/10/24 giờ)
- **Không bao giờ tự động lấy**: khi bộ nhớ đệm hết hạn chỉ báo "Bộ nhớ đệm đã hết hạn. Nhấn Làm mới để cập nhật RSS" — người dùng phải nhấn Làm mới để lấy lại
- Trạng thái đã đọc lưu cục bộ, còn nguyên sau khi khởi động lại
- Thanh công cụ phía trên tập trung cấu hình: phạm vi thời gian bài viết (N ngày gần nhất), số lượng đồng thời, hết thời gian yêu cầu, thời gian bộ nhớ đệm
- Đổi phạm vi thời gian / thời gian bộ nhớ đệm chỉ lọc và vẽ lại cục bộ, không yêu cầu mạng
- Lấy luôn giữ 7 ngày bài viết gần nhất (cửa sổ lấy tách khỏi ngày hiển thị), đổi ngày hiển thị có hiệu lực ngay
- Chọn bài viết trong danh sách đánh dấu đã đọc (ghi có chống rung)
- Bài viết không phân tích được ngày không bị ẩn lặng
- Công tắc "Chưa đọc" trên thanh; mỗi nguồn bên trái hiển thị số lượng chưa đọc (ví dụ: `example.com (3)`)
- N nguồn lấy thất bại được tô đỏ bên trái, tổng thất bại trên thanh trạng thái
- Bản ghi thất bại được lưu vĩnh viễn (thông tin lỗi /thời gian/số lần liên tiếp), xem được sau khởi động lại; menu "Lỗi lấy dữ liệu" xem chi tiết; bản ghi tự xóa khi nguồn phục hồi
- "Làm mới nguồn" bên trái: làm mới chỉ nguồn đã chọn, không chạm vào nguồn khác
- Menu "Xóa đánh dấu đã đọc": xóa tập đã đọc để mọi bài viết hiển thị lại là chưa đọc
- Ngôn ngữ giao diện 11 thứ: Trung giản/Phồn thể, Anh, Nhật, Hàn, Tây Ban Nha, Bồ Đào Nha, Pháp, Đức, Ý, Việt (dropdown trên thanh; lần đầu khởi động tự nhận từ locale hệ thống, lựa chọn lưu trong config.json)

## Quốc tế hóa (i18n)

Giao diện hỗ trợ sẵn 11 ngôn ngữ, chuyển bằng dropdown trên thanh. Ngôn ngữ tự động nhận từ locale hệ thống lần khởi động đầu và lưu vào `config.json` (trường `language`).

| Ngôn ngữ | Tài liệu |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| **Tiếng Việt (`vi_VN`)** | **Tiếng Việt**(tài liệu này) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Khóa dịch bị thiếu sẽ lùi về Trung giản rồi Anh, nên bản dịch một phần không bao giờ làm sập ứng dụng. Hoan nghênh dịch mới — xem phần Góp ý dưới.

## Ảnh chụp màn hình

![gui](gui.webp)

## Chạy cục bộ

> Các bước dưới có thể giao trực tiếp cho tác nhân AI: kiểm tra môi trường → cài đặt phụ thuộc → kiểm tra.

**Yêu cầu trước**

- Python 3.8+ (kiểm tra bằng `python3 --version`)
- pip khả dụng (kiểm tra bằng `pip --version`)

**Các bước cài đặt**

```bash
# 1. Clone kho lưu trữ
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Cài đặt phụ thuộc
pip install -r requirements.txt
```

**Danh sách kiểm tra tác nhân** ( xác nhận mỗi bước rồi mới tiếp):

- [ ] `python3 --version` chạy
- [ ] `pip install -r requirements.txt` không lỗi (cài feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` không lỗi
- [ ] Chạy `python3 gui.py` mở cửa sổ (lần chạy đầu tạo `config.json`, nguồn mặc định có blog của tác giả)

**Vấn đề thường gặp**:

- pip chậm: thêm `-i https://pypi.tuna.tsinghua.edu.cn/simple` (bản gương Trung Quốc)
- Thiếu tkinter (Linux): `sudo apt install python3-tk`
- Sau lần chạy đầu nhắc người: nhấn nút "Làm mới" lấy bài viết, thêm nguồn của riêng bằng "＋ Thêm" bên trái

### Chạy chương trình

```bash
  python gui.py
```

Hoặc chỉ việc bấm đúp tệp khởi động (tự đổi sang thư mục dự án, tên và đuôi theo hệ điều hành):

- Windows: bấm đúp `rss-Windows.bat`
- macOS: bấm đúp `rss-Mac.command`
- Linux: bấm đúp `rss-Linux.sh` (đã có quyền thực thi)

## Cách dùng

1. Lần chạy đầu tự động tạo `config.json` (nguồn mặc định có blog của tác giả https://www.suiyan.cc/feed.xml)
2. Sau đó thêm/xóa nguồn RSS của riêng bằng "＋ Thêm" bên trái; cấu hình tự lưu vào `config.json` (tệp cục bộ, không đưa vào kho)
3. Sau lần khởi động đầu, nhấn nút "Làm mới" lấy bài viết

### Điều khiển GUI

- Thanh công cụ phía trên: làm mới, N ngày gần nhất, số lượng đồng thời, hết thời gian yêu cầu (giây), thời gian bộ nhớ đệm (giờ), tìm kiếm, đổi ngôn ngữ
- Thanh menu: Tệp (Làm mới bài viết / Hiển thị tất cả / Lỗi lấy dữ liệu / Xóa đánh dấu đã đọc / Thoát), Trợ giúp (Giới thiệu)
- Mở cửa sổ tự động tải bài viết từ bộ nhớ đệm, hiển thị giờ lấy và giờ hết hạn
- Bấm nguồn bên trái chỉ hiện bài của nguồn đó; bấm "Hiển thị tất cả" khôi phục
- Danh sách nguồn sắp xếp theo giờ bài mới nhất của từng site, mới nhất trước
- "＋ Thêm" bên trái thêm nguồn theo lô (mỗi dòng một cái, hoặc phân tách bằng phẩy), "Xóa" xóa nguồn đã chọn, "Làm mới nguồn" làm mới chỉ nguồn đã chọn
- Bấm đúp bài viết mở trong trình duyệt và đánh dấu đã đọc

## Cấu trúc dự án

```
.
├── gui.py            # Chương trình chính GUI
├── rss_core.py       # Mô-đun RSS cốt lõi
├── i18n.py           # Mô-đun quốc tế hóa (11 ngôn ngữ)
├── config.json       # Tệp cấu hình
├── requirements.txt  # Phụ thuộc
├── rss-Windows.bat     # Khởi động Windows
├── rss-Mac.command     # Khởi động macOS
├── rss-Linux.sh       # Khởi động Linux
├── gui.webp          # Ảnh chụp màn hình
├── rss.png           # Biểu tượng ứng dụng
├── zs.jpg            # Ảnh ủng hộ (bản gốc; cũng nhúng base64 trong gui.py, chạy không cần tệp này)
├── readme.md         # Tài liệu (Anh, mặc định)
├── readme_zh.md      # Tài liệu (Trung giản)
├── readme_zh_TW.md   # Tài liệu (Trung phồn thể)
├── readme_ja.md      # Tài liệu (Nhật)
├── readme_ko.md      # Tài liệu (Hàn)
├── readme_es.md      # Tài liệu (Tây Ban Nha)
├── readme_pt.md      # Tài liệu (Bồ Đào Nha)
├── readme_fr.md      # Tài liệu (Pháp)
├── readme_de.md      # Tài liệu (Đức)
├── readme_it.md      # Tài liệu (Ý)
└── readme_vi.md      # Tài liệu (Việt, tệp này)
```

## Phụ thuộc

- feedparser >= 6.0.0
- requests >= 2.25.0

## Tác giả

- Tác giả: J.sky
- Blog: https://www.suiyan.cc

## Ủng hộ

Nếu dự án này giúp ích, ủng hộ được hoan nghênh:

![Ủng hộ](zs.jpg)

## Góp ý

Hoan nghênh pull request: sửa lỗi, cải thiện trải nghiệm, tính năng mới. Hoan nghênh cả dịch mới — chỉ cần thêm khối ngôn ngữ vào i18n.py (khóa thiếu tự lùi về Trung). Có thể mở Issue trước để trình bày ý tưởng.
