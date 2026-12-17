# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Nguyễn Minh Tuấn
- **Lớp:** HCM-KS25-CNTT5
- **Link repository:** https://github.com/IT301A-KS25-HCM/HCM_KS25_CNTT5_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** claude.ai
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** 
https://claude.ai/share/9a739c27-ef0c-4be3-838b-d2a6c42befbb

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                           [100%]
================================================ warnings summary =================================================
C:\Users\LOQ\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14
  C:\Users\LOQ\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 1 warning in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS D:\RIKKE_BT_N1\IT301A_KS25_BT\Hackathon\starter-kit\phonedoc> & 'C:\Users\LOQ\AppData\Local\Programs\Python\Python314\python.exe' 'd:\RIKKE_BT_N1\IT301A_KS25_BT\Hackathon\starter-kit\phonedoc\kiem_chung.py'
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
PS D:\RIKKE_BT_N1\IT301A_KS25_BT\Hackathon\starter-kit\phonedoc> 

```


| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | Đúng | |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng | |
| TH4. Mã bảo hành không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Xấu nhất là máy ở cuối hàng hoặc không có trong hàng, phải duyệt qua cả n node. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ gán lại vài con trỏ (`prev.next`, `head`/`tail`) và giảm `_size`, không phụ thuộc n. |

Tổng cộng `roi_hang` là O(n) + O(1) = O(n).

Đổi sang danh sách liên kết đôi, độ phức tạp của cả `roi_hang` **không giảm**, vẫn là O(n). Danh sách đôi chỉ giúp bước gỡ node không cần theo dõi node đứng trước (nhờ có `node.prev`), nhưng bước gỡ vốn đã là O(1). Bước chiếm O(n) là bước tìm theo giá trị, mà tìm theo giá trị vẫn phải duyệt tuần tự từ đầu hàng nên liên kết đôi không cải thiện được.
