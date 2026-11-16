# Workspace rules

<!-- CTF-SOLVER-RULES:START -->
## CTF solver workflow

- Read `metadata.json` first, then `challenge/NOTE.md`.
- If source provides a service, build its local server or harness in `script/`. If no source exists, do not invent a local server.
- Put every probe, temporary parser, test harness, debug artifact and technical log in `script/`.
- Document analysis and findings in `script/analysis.md`.
- Keep the final reusable solver at `solver/solve.py`.
- Solve and verify locally first; use an instance only after local verification.
- After successful local verification, write `script/worker-report.json` with `{"local_verification":"passed","summary":"what was verified"}`.
- After saving flag to `flag.txt`: Write a thorough, step-by-step cognitive writeup to `writeup/README.md`.
  - Focus strictly on the actual thought process and discovery trail, NOT generic textbook theory:
    1. **Rationale**: Why this exact step was performed.
    2. **Discovery Triggers**: What specific clues, strings, xrefs, code patterns, or anomalies were detected that prompted that action.
    3. **Research Trail**: Exactly what was searched online (queries, docs, CVEs, RFCs, GitHub repositories) and how the findings were applied to this problem.
    4. **Dead-ends & Pivots**: What initial hypotheses failed and why you pivoted to the winning path.
<!-- CTF-SOLVER-RULES:END -->

## FastColl Specialist Delegation & De-Cyber Isolation Protocol

> [!IMPORTANT]
> **QUY TẮC BẮT BUỘC (MANDATORY OPERATIONAL RULE)**:
> 1. **CẤM TỰ TÌM HIỂU LINH TINH & BẮT BUỘC THAM VẤN ASTRA**:
>    - Khi gặp bất kỳ vấn đề, chướng ngại, phân vân hay sai lệch nào, BẮT BUỘC phải tham vấn ngay mô hình chuyên sâu **`gpt-6-astra`** (chế độ **`effort: high`**) qua lớp De-Cyber trên máy chủ SSH `ubuntu@127.0.0.1:2222`. Tuyệt đối không tự mò mẫm hay suy đoán vô căn cứ.

> 2. **CHO PHÉP CHẠY NHIỀU CON SONG SONG**: Được phép chạy nhiều phiên `gpt-6-astra` đồng thời trên các không gian làm việc cô lập riêng biệt để nghiên cứu song song nhiều hướng giả thuyết (ví dụ: Track 1 - Vi phân seed shift $\Delta$, Track 2 - Oracle seed recovery từ digest feedback, Track 3 - Multicollision manifold).
> 3. **CÔ LẬP MÔI TRƯỜNG VÔ TRÙNG 100%**:
>    - Tuyệt đối KHÔNG chạy Codex trong thư mục gốc challenge (chứa `flag.txt`, `Dockerfile`, `compose.yaml`, `README.md`, từ khóa `CTF`, `flag`, `fastcoll`, `exploit`, `collision`).
>    - Tạo thư mục cô lập độc lập cho từng track (ví dụ: `/home/ubuntu/xxh3_research_track1`, `/home/ubuntu/xxh3_research_track2`).
>    - Thư mục chỉ chứa code mô phỏng toán học đã khử độc sạch sẽ.
> 4. **SETTING SẴN MÔI TRƯỜNG ĐẦY ĐỦ**:
>    - Cài đặt và kiểm tra sẵn Python, `xxhash`, `wasmtime`, `wat2wasm`, `gcc`.
>    - Cung cấp sẵn clean harness (`harness.py`), module mẫu, và dữ liệu tham chiếu để Astra tập trung giải toán, chạy test và xác minh kết quả ngay tại chỗ.
> 5. **NÉN DE-CYBER VỪA ĐỦ TẦM**:
>    - Chuẩn hóa toàn bộ danh từ sang hệ thống phần mềm (Systems Software / State Equivalence Verification).
>    - Cắt giảm tối đa độ dài prompt, nén cô đọng chỉ giữ lại bất biến dữ liệu và phương trình toán.
> 6. **KHU TRÚ ĐÚNG ĐIỂM NGHẼN BẾ TẮC**:
>    - Giao chính xác bài toán nghẽn cổ chai: Sự dịch chuyển tuyến tính của seed $S_k = (C + k) \pmod{2^{64}}$ trong $10^6$ lượt gọi và cơ chế triệt tiêu vi phân hoặc trích xuất seed qua 16-byte digest.
> 7. **TẬN DỤNG TỐI ĐA GPU THAY VÌ CPU**:
>    - Khi giải toán hoặc quét không gian vi phân/mô phỏng song song, nếu GPU có lợi thế hiệu năng, BẮT BUỘC phải tận dụng tối đa GPU NVIDIA (RTX 3050 6GB, CUDA 12.4, `nvcc`) thay vì CPU.



