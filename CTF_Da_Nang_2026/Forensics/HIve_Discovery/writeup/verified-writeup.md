# HIve Discovery — Writeup đã kiểm chứng

## Đề bài

> I have a persistent key's value to keep me alive at the system. Discover the
> hives and chase me!

Mục tiêu là tìm persistence trong Windows Registry, sau đó lấy **tên value**
được dùng để giữ payload tồn tại sau khi khởi động.

## Đáp án

```text
698FCE57T
```

Đây là chuỗi nhập trực tiếp, **không** bọc trong `flag{}`.

## 1. Xác định phân vùng Windows

Image là MBR; dùng `mmls` để lấy offset phân vùng NTFS:

```bash
mmls challenge/DDC-images/ddc2026-image.raw
```

Kết quả cho phân vùng NTFS bắt đầu ở sector `56`:

```text
000:000   0000000056   0041926079   0041926024   NTFS / exFAT (0x07)
```

Mọi lệnh Sleuth Kit tiếp theo cần dùng `-o 56`.

## 2. Tìm Registry hive cần thiết

Persistence máy-wide thường nằm trong hive `SOFTWARE`. Tìm hive bằng:

```bash
fls -o 56 -r -p challenge/DDC-images/ddc2026-image.raw \
  | rg -i 'WINDOWS/system32/config/software$'
```

Hive active là:

```text
3572-128-3:  WINDOWS/system32/config/software
```

Trích hive ra để đọc Registry:

```bash
icat -o 56 challenge/DDC-images/ddc2026-image.raw 3572-128-3 \
  > script/hives/SOFTWARE
```

## 3. Kiểm tra Run key

`HKLM\Software\Microsoft\Windows\CurrentVersion\Run` là persistence phổ biến:
các chương trình được khai báo ở đây chạy khi hệ thống/user đăng nhập.

```bash
reged -x script/hives/SOFTWARE \
  'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Run' \
  script/current-run.reg
```

Nội dung key:

```reg
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Run]
"VMware User Process"="\"C:\\Program Files\\VMware\\VMware Tools\\vmtoolsd.exe\" -n vmusr"
"698FCE57T"="C:\\Windows\\System32\\vmx64to32.exe"
```

## 4. Phân biệt value name và value data

Registry entry có hai phần:

| Thành phần | Giá trị |
| --- | --- |
| Value name | `698FCE57T` |
| Value data | `C:\Windows\System32\vmx64to32.exe` |

`vmx64to32.exe` là payload được Run key gọi. Còn `698FCE57T` là tên value
ngẫu nhiên, không giống value VMware hợp lệ và là chuỗi mà đề bài ám chỉ bằng
“persistent key's value”. Vì vậy đáp án là **value name**, không phải đường
dẫn trong value data.

## 5. Corroboration: payload thực sự đã chạy

Các artefact bên dưới không cần thiết để đọc đáp án, nhưng xác nhận entry này
không phải value rác:

```bash
fls -o 56 -r -p challenge/DDC-images/ddc2026-image.raw \
  | rg -i 'VMX64TO32|LIBMAINDLL-3|VMX64TO32.EXE.*\.pf'
```

Tìm được:

```text
WINDOWS/system32/vmx64to32.exe
WINDOWS/system32/libmainDLL-3.dll
WINDOWS/Prefetch/VMX64TO32.EXE-1AA8A9D1.pf
```

Prefetch ghi nhận `VMX64TO32.EXE` đã chạy một lần và tham chiếu
`LIBMAINDLL-3.DLL` cùng `WININET.DLL`. Điều này khớp hoàn toàn với Run value
data ở trên.

## 6. Các false lead cần loại bỏ

- `https://vku.udn.vn` chỉ là URL mà DLL mở qua WinINet. Nó là network IOC,
  không phải giá trị persistence và không phải đáp án.
- Chuỗi kiểu `WD-WM3493798728` xuất hiện trong WMI repository chỉ là câu ví dụ
  của class `Win32_PhysicalMedia` (“Example: ... for a disk serial number”),
  không phải serial của VM hoặc của payload.
- Không bọc đáp án thành `flag{698FCE57T}`. Challenge nhận chuỗi trần.

## Kết luận

Lần theo NTFS partition → `SOFTWARE` hive → `HKLM...Run` cho thấy entry lạ duy
nhất là:

```text
698FCE57T -> C:\Windows\System32\vmx64to32.exe
```

Vì đề hỏi value dùng để persistence, đáp án là:

```text
698FCE57T
```
