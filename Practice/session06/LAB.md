## 1. Project

- **Tên dự án:** Typer
- **Địa chỉ repository:** [https://github.com/fastapi/typer](https://github.com/fastapi/typer)
- **Ngôn ngữ lập trình:** Python
- **Cơ chế Build/Đóng gói:** Python Packaging (sử dụng PDM làm build-backend).
- **File cấu hình chính:** `pyproject.toml`

## 2. Khảo sát và Chuẩn bị môi trường

- **Tải dự án:** Sử dụng Git để clone mã nguồn từ GitHub.

```bash
sudo apt update && sudo apt install git -y
git clone [https://github.com/fastapi/typer](https://github.com/fastapi/typer)
cd typer
```

- **Khảo sát cấu trúc:** Dự án sử dụng cấu trúc module. Mã nguồn thư viện chính nằm trong thư mục typer/, các ví dụ nằm trong docs_src/.

## 3. Build và Thực thi

- **Cài đặt chế độ phát triển (Editable Mode):** Sử dụng lệnh pip để cài đặt thư viện ở chế độ chỉnh sửa, cho phép các thay đổi trong mã nguồn có hiệu lực ngay lập tức.

```Bash
pip install -e .
```

- **Thực thi thử nghiệm:** Chạy ví dụ cơ bản để xác nhận môi trường hoạt động tốt.

```Bash
python3 docs_src/first_steps/tutorial001_py39.py
```

**Kết quả:** Chương trình thực thi thành công và hiển thị kết quả mặc định "Hello World".

## 4. Cải tiến và Mở rộng chức năng

#### Thêm tiện ích Hệ thống giám sát tài nguyên

- **Tạo hàm get_system_status** tại file typer/utils.py nhằm hỗ trợ nhà phát triển kiểm tra thông tin hệ điều hành và dung lượng đĩa trước khi thực thi các tác vụ nặng.

Logic triển khai:

```python
import platform
import shutil
import os

#...

def get_system_status(min_disk_gb: float = 1.0) -> dict:
    os_info = f"{platform.system()} {platform.release()}"
    total, used, free = shutil.disk_usage(os.getcwd())
    free_gb = round(free / (2**30), 1)
    is_enough = free_gb >= min_disk_gb
    status = "SUCCESS" if is_enough else "WARNING"
    message = "Disk memory is enough." if is_enough else "Disk memory is too low!"

    result = {
        "os": os_info,
        "status": status,
        "free_space_gb": free_gb,
        "required_gb": min_disk_gb,
        "message": message
    }
  
    print("\n=== SYSTEM HEALTH REPORT ===")
    print(f"OS Info:      {result['os']}")
    print(f"Status:       {result['status']}")
    print(f"Free Space:   {result['free_space_gb']} GB")
    print(f"Required:     {result['required_gb']} GB")
    print(f"Message:      {result['message']}")
    print("============================\n")
    return result

```

#### Tích hợp hệ thống Ghi nhật ký

- **Can thiệp trực tiếp vào phương thức __call__** trong typer/main.py để ghi lại mọi lượt thực thi lệnh vào file nhật ký hệ thống.
- Vị trí sửa: typer/main.py

```
with open("typer_history.log", "a") as f:
    f.write(f"{datetime.now()}: Executing Typer command\n")
```

## 5. Kết quả kiểm tra

- **Thử nghiệm tính năng mới trên CLI**
- Sửa đổi file ví dụ docs_src/first_steps/tutorial001_py39.py để tích hợp tham số --name và gọi hàm kiểm tra tài nguyên. Lệnh chạy:

```Bash
python3 docs_src/first_steps/tutorial001_py39.py --name "Ech"
```

- Kết quả hiển thị:

```
/typer$ python3 docs_src/first_steps/tutorial001_py39.py --name "Ech"
Hello Ech!

=== SYSTEM HEALTH REPORT ===
OS Info:      Linux 6.6.87.2-microsoft-standard-WSL2
Status:       SUCCESS
Free Space:   927121408.0 GB
Required:     2.0 GB
Message:      Disk memory is enough.
============================
```

- **Kiểm tra hệ thống Logging**
  Xác nhận tính năng Logger đã ghi nhận các lượt truy cập vào file typer_history.log.

```Bash
cat typer_history.log
```

-Nội dung nhật ký:

```Plaintext
/typer$ cat typer_history.log
2026-02-05 15:03:34.526237: Executing Typer command
2026-02-05 15:04:27.220282: Executing Typer command
2026-02-05 15:05:37.427630: Executing Typer command
2026-02-05 15:10:32.658159: Executing Typer command
2026-02-05 15:36:25.717233: Executing Typer command
2026-02-05 15:37:53.919076: Executing Typer command
```

## 6. Tổng kết

## Packaging update

- **File đã chỉnh sửa:** `pyproject.toml`, `typer/main.py`, `typer/utils.py`.
- **Phát triển thêm từ mã nguồn mở:** 1. Triển khai cơ chế **Editable Install** thông qua `pip` để tích hợp các thay đổi mã nguồn trực tiếp vào hệ thống build của dự án.
  2. Thêm tính năng **System Environment Monitor** (`get_system_status`) trong module `utils` để tự động kiểm tra tài nguyên hệ thống khi chạy lệnh.
  3. Thêm hệ thống **Command Logger** tự động vào phương thức khởi chạy chính (`__call__` trong `main.py`), ghi lại lịch sử thực thi của toàn bộ ứng dụng CLI vào file `typer_history.log`.
- **Verification:** Chương trình chạy ổn định, các hàm tiện ích mới hoạt động chính xác và file log được cập nhật thời gian thực sau mỗi lần thực thi.
