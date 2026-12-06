# Quy luật chọn 4 bộ ba what3words cho Crypto Wallet

> Trạng thái: Quy luật **dự kiến** từ các lời gọi trong mã Java/JNI, không phải quy tắc được triển khai đầy đủ. APK phát hành dùng một geospatial service stub luôn trả về true. Chưa xác định được seed phrase/flag của challenge. Không sử dụng writeup hay flag có sẵn.

## 1. Tọa độ đích trong đúng thứ tự native

| Mã IATA | Tên | Lat | Lon |
| --- | --- | ---: | ---: |
| ORD | Chicago O'Hare | 41.991750 | -87.889806 |
| LAX | Los Angeles International | 33.941589 | -118.408530 |
| MSP | Minneapolis–Saint Paul | 44.884755 | -93.222284 |
| JFK | John F. Kennedy International | 40.641311 | -73.778139 |

Source: `NativeVerifier.targetCoordinates()` extracted from `lib/x86_64/libwalletverify.so` by following native data load order.

## 2. Định nghĩa bộ ba và quan hệ vị trí

Với 12 từ nhập `w[0..11]`, tạo 4 nhóm:

```python
triples = [words[i:i+3] for i in range(0, 12, 3)]
references = ["///" + ".".join(t) for t in triples]
```

Nếu dịch vụ giải mã what3words hoạt động, mỗi triple `T_i` có một tọa độ `Q_i`. Tọa độ sân bay là `P_j`. Đặt `M[i][j] = (haversine(Q_i, P_j) <= 900)`.

**Điều kiện vị trí dự kiến**:

`exists permutation pi in S4 such that all(M[i][pi[i]] for i in range(4))`.

*Đây là phép ghép một-một, không phải cố định nhóm 0 vào ORD, nhóm 1 vào LAX...*. Hàm JNI `hasPerfectMatching(boolean[16])` duyệt 24 hoán vị.

Ví dụ Python:

```python
from itertools import permutations
def perfect_matching(M):
    return any(all(M[i][p[i]] for i in range(4))
               for p in permutations(range(4)))
```

## 3. Bộ lọc bổ sung

Theo `MainActivity.z()`:

1. Đúng 12 từ sau khi trim và chuyển lowercase, các từ phải khớp regex `[a-z]+`.
2. Checksum theo APK: từ **không thuộc BIP39 bị bỏ qua** khi tạo dãy chỉ số 11-bit, nhưng tất cả 12 từ gốc vẫn được dùng trong PBKDF2. Đây là lỗi; không thể chỉ dùng bộ kiểm tra BIP39 chuẩn cho mọi phrase.
3. Mnemonic gốc (12 từ) -> NFKD -> PBKDF2-HMAC-SHA512, 2048 vòng, salt `mnemonic`.
4. BIP32 Ethereum HD path `m/44'/60'/0'/0/0` -> địa chỉ `0xdc7d8b278af5f31fed5fe68f50be6d02404fb522`.
5. Private key 32 bytes -> SHA256(private key || `FortID/cryptocurrency-wallet/flag/v1`) -> AES-256-GCM decrypt với nonce, ciphertext và AAD đã có. GCM tag phải hợp lệ.

### Phân biệt thiết kế với thực tế

`VicinityClient` sử dụng `PendingPartnershipVicinityService`. `checkObjectVicinity(ref, point, 900)` **luôn trả về `VicinityResult(true, ...)`**, bất kể `ref` và tọa độ. Trong bản APK thực tế, điều kiện vị trí **không hề loại bỏ bất kỳ phrase nào**. Bốn vị trí chỉ là *manh mối được mã hóa trong chương trình*. Điều kiện mạnh thực tế là checksum và địa chỉ Ethereum.

## 4. Chứng minh điều kiện 900m + checksum không duy nhất

Đã viết và chạy `python3 script/selection_rule.py` sử dụng bản giải mã offline WhatFreeWords, với Haversine <=900m thật sự.

Số triple **hoàn toàn thuộc BIP39** trong bán kính <=900m:

- ORD: 13.818
- LAX: 14.039
- MSP: 13.982
- JFK: 13.921

Không gian ước tính cho một thứ tự: `37.759.053.002.146.644` phrase; xấp xỉ 1/16 (tức `~2.359.940.812.634.165`) vượt checksum ngẫu nhiên. Nếu xét 24 thứ tự, kích thước tìm kiếm tăng 24 lần (có thể trùng lặp nếu cùng triple thuộc nhiều vùng, nhưng các sân bay cách xa nhau nên không trùng trong tập địa lý).

Hai ví dụ **đều vượt điều kiện địa lý và checksum BIP39**, nhưng **không khớp ví mục tiêu**:

1. `soon mirror bronze honey indoor slide chair orange miss snake topic movie`
   - ORD: 18.76m; LAX: 6.68m; MSP: 9.84m; JFK: 23.17m
   - Ethereum address: `0x06730fb32b105c5077588c6c04c6b205bd513fc6`
2. `soon mirror bronze honey indoor slide chair orange miss dirt fruit legend`
   - ORD: 18.76m; LAX: 6.68m; MSP: 9.84m; JFK: 28.44m
   - Ethereum address: `0xa7081f98a08c30327bdc1ebc5bd1dba577c2c9de`

Cả hai không phải flag hoặc seed thật. Các ví dụ chứng tỏ **không thể suy ra quy luật chọn một bộ ba duy nhất chỉ từ vị trí/900m/checksum**.

## 5. Mã chạy và cách thử

```bash
cd /home/light/Workspace/CTF/Platform_fortid_CTF/rev/Crypto_Wallet
python3 script/selection_rule.py
python3 script/generate_pools.py
python3 script/nearest_pools.py 20
python3 script/search_anywords.py --top 20 --permute --workers 8
```

- `script/selection_rule.py` kiểm tra geolocation, matching, APK checksum, đúng địa chỉ Ethereum, và in ví dụ.
- `script/generate_pools.py` tạo các triple hợp lệ BIP39 theo bán kính (có đệm 6m để không bỏ sót do sai số lưới; `selection_rule.py` lọc đúng <=900m).
- `script/search_anywords.py` dò phiên bản không yêu cầu toàn bộ 12 từ phải thuộc danh sách BIP39.

## 6. Kết luận

Quy luật toán học về geolocation/matching đã khôi phục được, nhưng **chưa có quy luật chọn duy nhất seed**. Để giải được challenge cần thêm manh mối về cách tác giả tạo phrase hoặc một lỗ hổng mật mã riêng. Địa chỉ Ethereum chỉ là phép kiểm tra ứng viên, không có phép đảo trực tiếp để khôi phục phrase.
