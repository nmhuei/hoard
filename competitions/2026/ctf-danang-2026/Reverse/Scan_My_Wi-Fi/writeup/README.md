# Writeup: Scan My Wi-Fi

## Ý tưởng giải

Đề yêu cầu *extract the whole firmware and check the credential*, nhưng platform không phát file hay instance. Vì vậy **board đang cắm vào máy chính là challenge payload**. Luồng giải là:

```text
USB device → cổng UART → xác định ESP32 → đọc toàn bộ flash
→ đọc partition table → tìm NVS → parse sta.ssid / sta.pswd → submit credential
```

Không cần disassemble toàn bộ hai app partition. ESP-IDF lưu Wi-Fi station configuration trong NVS, nên khi tìm đúng NVS thì đây là đường ngắn và đáng tin cậy nhất tới password.

> Mọi lệnh dưới đây chỉ đọc thiết bị. Không dùng `write-flash`, `erase-flash`, hoặc bất kỳ lệnh nào ghi vào ESP32.

## 1. Xác định thiết bị nào vừa cắm

### Làm gì

Mở một terminal, cắm board rồi chạy:

```bash
lsusb
dmesg -w
```

Kết quả quan trọng:

```text
10c4:ea60 Silicon Labs CP2102 USB to UART Bridge
cp210x converter now attached to ttyUSB0
```

Kiểm tra lại node thiết bị:

```bash
ls -l /dev/ttyUSB0
udevadm info --query=all --name=/dev/ttyUSB0 | rg 'ID_MODEL|ID_VENDOR|DEVNAME'
```

### Vì sao phải làm như vậy

`CP2102` không phải chip chạy firmware; nó chỉ chuyển USB thành UART. Cần biết **cổng** nào đi tới board thật để đọc boot log và dùng công cụ flash. `dmesg` nối USB bridge với `/dev/ttyUSB0`; nếu chỉ nhìn `lsusb` thì vẫn chưa biết cổng serial nào cần dùng.

Có thể chạy thêm:

```bash
lsblk
```

Nếu board là USB mass-storage thì nó sẽ xuất hiện như `/dev/sdX`. Ở bài này không có block device mới, nên không thể tìm firmware bằng `mount`/`binwalk` trên USB; phải đi qua UART.

## 2. Đọc serial console để nhận diện chip phía sau CP2102

### Làm gì

```bash
screen /dev/ttyUSB0 115200
```

Nếu `screen` báo terminating nhưng port vẫn bận, kiểm tra session cũ:

```bash
screen -ls
screen -r <session-id>
```

Hoặc đóng session **của chính mình** trước khi mở lại:

```bash
screen -S <session-id> -X quit
screen /dev/ttyUSB0 115200
```

Thoát `screen` bằng `Ctrl-A`, sau đó `K`, rồi xác nhận `y`; detach không đóng cổng bằng `Ctrl-A`, sau đó `d`.

### Vì sao phải làm như vậy

CP2102 có thể nối với ESP32, STM32, router SoC, hoặc nhiều loại board khác. Boot log cho biết chip/SDK thật sự là gì và baud rate nào đúng. Với board này, log chứa ESP-IDF và Wi-Fi, ví dụ:

```text
Mất kết nối WiFi, đang thử kết nối lại...
wifi:sta is connecting, cannot set config
```

Do đó ta có căn cứ để dùng `esptool`—công cụ ROM bootloader cho ESP chips—thay vì đoán công cụ chỉ từ CP2102.

`screen` chỉ quan sát output; nó không dump firmware. Nó cũng giữ độc quyền `/dev/ttyUSB0`, vì vậy phải detach/quit nó trước khi chạy `esptool`.

## 3. Cài esptool và xác định chính xác kích thước flash

### Làm gì

Tạo môi trường riêng trong workspace để không cài package vào hệ thống:

```bash
python3 -m venv script/.venv
script/.venv/bin/pip install esptool
```

Sau khi đã đóng `screen`, chạy:

```bash
script/.venv/bin/esptool \
  --chip auto --port /dev/ttyUSB0 --baud 115200 flash-id
```

Kết quả của board:

```text
Chip type: ESP32-D0WD-V3 (revision v3.1)
Detected flash size: 4MB
MAC: ec:c9:ff:fe:24:d4
```

### Vì sao phải làm như vậy

`flash-id` giao tiếp với ROM bootloader và chỉ đọc metadata. Nó có thể reset board qua chân DTR/RTS của CP2102, nhưng **không ghi flash**.

Điểm quan trọng nhất là `Detected flash size: 4MB`. Biết giới hạn này mới biết full dump phải là:

```text
start = 0x000000
length = 0x400000 = 4 × 1024 × 1024 bytes
```

Dump ngắn hơn có thể bỏ sót NVS/configuration ở cuối flash; dump dài hơn chỉ thêm dữ liệu không tồn tại.

## 4. Dump full firmware an toàn

### Tại sao không đọc một lượt 4 MiB?

Lệnh thông thường là:

```bash
esptool --chip esp32 --port /dev/ttyUSB0 --baud 115200 \
  read-flash 0x000000 0x400000 firmware.bin
```

Nhưng board/serial link này bị lỗi `Packet content transfer stopped` hoặc `Read more than expected` trong một lượt đọc dài. Đây là lỗi truyền UART, không phải dấu hiệu flash chỉ có một phần.

Vì vậy chia 4 MiB thành 64 chunk 64 KiB. Mỗi chunk là một kết nối bootloader mới; một lỗi không làm mất các chunk đã đọc thành công. Script chỉ ghép image sau khi kiểm tra **đủ 64 chunk, mỗi chunk đúng 65,536 byte**.

### Làm gì

Chọn output/chunk directory chưa tồn tại để script không ghi đè backup cũ:

```bash
python3 script/dump_flash_chunks.py \
  --port /dev/ttyUSB0 \
  --esptool script/.venv/bin/esptool \
  --flash-size 0x400000 \
  --chunk-size 0x10000 \
  --chunks-dir script/flash-chunks-repeat \
  --output script/firmware-repeat-4mb.bin
```

Script sẽ mất vài phút. Mỗi lượt `read-flash` là read-only; hard reset sau lượt đọc là hành vi bình thường của esptool.

### Xác minh dump

```bash
stat -c '%n %s bytes' script/firmware-repeat-4mb.bin
sha256sum script/firmware-repeat-4mb.bin
find script/flash-chunks-repeat -maxdepth 1 -type f \
  -name '[0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f].bin' \
  -size 65536c | wc -l
```

Điều kiện đúng là image có `4194304` byte và count là `64`. Dump đã dùng trong bài có hash:

```text
06b91f35394e1f68ccf91ecb9faecc5b61c2e8e847bc1bd140c367f1369a7597
```

## 5. Tìm partition NVS

### Làm gì

ESP-IDF partition table nằm tại `0x8000`:

```bash
xxd -g1 -s 0x8000 -l 0x100 script/firmware-repeat-4mb.bin
```

Các entry bắt đầu bằng magic `aa 50`. Bảng của board này cho:

| Label | Type | Offset | Size | Ý nghĩa |
| --- | --- | ---: | ---: | --- |
| `nvs` | data | `0x9000` | `0x5000` | cấu hình persistent, gồm Wi-Fi |
| `otadata` | data | `0xE000` | `0x2000` | chọn OTA app active |
| `app0` | app | `0x10000` | `0x140000` | firmware slot 0 |
| `app1` | app | `0x150000` | `0x140000` | firmware slot 1 |
| `spiffs` | data | `0x290000` | `0x160000` | filesystem |

### Vì sao phải làm như vậy

Khi biết partition table, không cần search mù trong 4 MiB hoặc decompile app ngay. `nvs` có tên và type rõ ràng, là nơi ESP-IDF lưu Wi-Fi setting sau khi gọi `esp_wifi_set_config`.

## 6. Đọc đúng SSID và password từ NVS

### Làm gì

Chạy solver offline trên image:

```bash
python3 solver/solve.py \
  --firmware script/firmware-repeat-4mb.bin
```

Output cần nhận:

```text
SSID: VKUDDC_2026
Password: Dr8g0n@fe24d4edca00
```

### Vì sao solver tìm được credential

NVS được tạo từ các entry 32 byte. Một entry có key ở vùng byte `+8..+23`, nên solver tìm hai key có ý nghĩa trực tiếp:

```text
sta.ssid
sta.pswd
```

Trong dump này:

```text
0xB8E0  entry của sta.ssid
0xB904  payload SSID = VKUDDC_2026

0xB960  entry của sta.pswd
0xB980  payload password = Dr8g0n@fe24d4edca00\0
```

Điểm cần cẩn thận: header `sta.pswd` kết thúc với bytes:

```text
61 06 30 63
```

Byte cuối `63` là ASCII `c`, nhưng nó thuộc CRC của NVS entry. Nếu chỉ chạy `strings`, kết quả có thể trông như `cDr8g0n...` và dẫn tới password sai. Ta phải lấy payload từ entry kế tiếp (`0xB980`), nơi byte đầu là `44` = `D`.

Do đó credential đúng là:

| Field | Value |
| --- | --- |
| SSID | `VKUDDC_2026` |
| Password | `Dr8g0n@fe24d4edca00` |

## 7. Xác định kiểu security

NVS có `sta.minauth = 3`. Trong enum ESP-IDF, đây là ngưỡng `WPA2-PSK`; vì vậy nếu cần dùng credential để kết nối thì chọn WPA2-Personal/WPA2-PSK. Các cờ PMF/SAE có trong firmware không biến nó thành WPA3-only.

Log `Mất kết nối WiFi...` chỉ nói board chưa associate được tại vị trí kiểm tra; nó không phủ định credential, vì credential đã được đọc trực tiếp từ non-volatile storage. Nguyên nhân có thể là AP ngoài vùng phủ, password bị đổi trên AP, hoặc policy của AP.

## 8. Submit flag

Đề yêu cầu credential, và platform metadata hiện đánh dấu challenge là solved. Giá trị đã được chấp nhận là password nguyên văn:

```text
Dr8g0n@fe24d4edca00
```

Không thêm `flag{}` hoặc byte `c` ở đầu.

## Troubleshooting

| Hiện tượng | Nguyên nhân hợp lý | Cách xử lý |
| --- | --- | --- |
| Không có `/dev/ttyUSB0` | board chưa được nhận hoặc cable chỉ cấp nguồn | xem `dmesg -w`, rút/cắm lại cable data |
| `screen is terminating` nhưng port bận | `screen` cũ đã detach | `screen -ls`, rồi `screen -r <id>` hoặc quit session của mình |
| `Device or resource busy` | `screen`, `minicom`, hay esptool khác giữ UART | `lsof /dev/ttyUSB0`; đóng process đang giữ port |
| Dump dài bị `Packet content transfer stopped` | UART link không ổn định trong session dài | dùng `dump_flash_chunks.py` với 64 KiB/chunk |
| `strings` cho `cDr8g0n...` | byte `c` là CRC header | parse payload từ `0xB980`, dùng solver |

## Artifacts

- [Full firmware dump](../script/firmware-esp32-4mb-complete.bin)
- [Chunked dump helper](../script/dump_flash_chunks.py)
- [Offline NVS solver](../solver/solve.py)
- [Technical analysis and offsets](../script/analysis.md)
- [Local verification report](../script/worker-report.json)
