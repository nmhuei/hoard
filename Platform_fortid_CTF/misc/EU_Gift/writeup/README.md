# Writeup: EU Gift

| Property | Value |
| :--- | :--- |
| **Category** | `misc` |
| **Points** | `136` |
| **Author** | ipaljak |
| **Solves** | 82 |

---

## 📝 Challenge Overview

🇪🇺 All EU citizens get free education, free healthcare, and a free flag! 🇪🇺

---

## 🔍 Luồng logic giải

### 1. Vì sao đọc `app.py` trước, không đoán mò?
Vì cổng duy nhất ra flag là `GET /flag/<id>` → `evaluate_claims`. Đọc code thấy nó chỉ xét đúng một thứ là `issuing_country` có nằm trong `BLOCKED_COUNTRIES` hay không. Vậy toàn bộ bài toán thu về: tìm một nước lọt qua được blocklist. Không cần quan tâm template, QR, CSS.

### 2. Vì sao đi diff blocklist với `pycountry`?
Vì comment trong `config.yml` nói block “all countries that haven't yet released the official EUDI wallet” — nghe như allowlist nhỏ, nhưng file liệt kê tới 249 dòng, bằng đúng số mã ISO. Khi một deny-list phủ gần hết không gian mã, cách nhanh nhất tìm lỗ là diff hai tập hợp để xem còn sót mã nào. Kết quả diff ra đúng một mã `NO`, còn phía blocklist dư ra một giá trị `False`. Đó là dấu hiệu đặc trưng của lỗi parse YAML (`- NO` không quote thành boolean), nên đào tiếp vào dòng đó thay vì thử từng nước.

### 3. Vì sao nghĩ tới session-confusion thay vì forge chữ ký?
Vì `app.py` không hề tự verify credential — nó gọi sang EVS (`evs.fortid.com`) bằng `api_key` lộ ngay trong handout, và hai endpoint `/verification-session/<id>/status`, `/flag/<id>` nhận UUID bất kỳ rồi mang đi hỏi EVS. Không có chỗ nào bind session với browser/cookie. Vậy nếu tự tạo được một EVS session hợp lệ (mang `NO`) bằng chính key đó, app remote sẽ nhìn thấy nó như session của nó. Để kiểm chứng, tạo một session rác rồi gọi qua app remote: app trả `IN_PROGRESS` thay vì 404 — xác nhận hai bên dùng chung backend/key, không check sở hữu.

### 4. Vì sao tạo session `trust_all` thay vì chain vào FortID Dev CA?
Vì `trust_config` của EVS chấp nhận chuỗi `"trust_all"` (thử `[]`/`{}` đều 400, `"trust_all"` lại 200). Dùng trust của attacker thì không cần private key của CA, vẫn qua được bước verify chữ ký. Đây là lựa chọn ít sức nhất để có một `VERIFICATION_SUCCEEDED` mang `NO`.

### 5. Vì sao dùng Wallet/Issuer chính chủ thay vì tự nắn JWE?
Vì sau khi có session, wallet phải POST `response=<JWE>` (mã hóa ECDH-ES + A256GCM bằng key tạm trong `client_metadata`). Thử POST `vp_token`, `state`, JWT `alg:none` đều chỉ nhận 400/422 — tự nắn JWE tốn công mà dễ sai. FortID đã có sẵn Wallet (`ews`) + Issuer (`eis`) + cách lấy token (`cape`) trong docs công khai, chúng tự lo phần mã hóa. Vậy chỉ cần: xin token → tạo wallet → nhờ `fortid_issuer` issue một PID có `issuing_country=NO` → cho wallet present vào đúng session `trust_all` vừa tạo. EVS lập tức chuyển `SUCCEEDED` với `presentedClaims={issuing_country:NO}`.

### 6. Vì sao lấy flag bằng `GET /flag/<vsid>` của attacker?
Vì bước 3 đã chứng minh app không phân biệt session ai tạo. Mang `vsid` của attacker (đã `SUCCEEDED` + `NO`) sang app remote, app tự đánh giá `allowed` và nhả ảnh flag (Haaland, 126KB JPEG). Không cần QR/scan gì thêm.

---

## 💻 PoC

Exploit script: [`../solver/solve.py`](../solver/solve.py).

```bash
python3 ../solver/solve.py --url https://eu-gift-ac47eaf0bafc.inst10.ctf.fortid.com
```

---

## 🚩 Flag

- Status: `- [x] Solved`
- Flag: `FortID{Erl1ng_15_7h3_5olut1on_7o_Th3_Norw4y_Pr0bl3m}`
