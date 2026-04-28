# Git Commit Random Date Generator

## Giới thiệu

Script Python này tạo ra **136 commits git** với ngày ngẫu nhiên trong khoảng thời gian:
- **2024**: 01/01/2024 - 31/12/2024
- **2025**: 01/01/2025 - 31/12/2025  
- **2026**: 01/01/2026 - 28/04/2026

## Lý do tạo script

Script được tạo để:
1. **Test Git**: Kiểm tra khả năng tạo commit với ngày tùy chỉnh (backdated commits)
2. **Demo**: Trình bày cách sử dụng biến môi trường `GIT_AUTHOR_DATE` và `GIT_COMMITTER_DATE`
3. **Tạo dữ liệu mẫu**: Tạo lịch sử commit giả lập để test hoặc demo

## Cách hoạt động

### 1. Khởi tạo Repository
- Kiểm tra nếu chưa có `.git`, khởi tạo mới với `git init`
- Cấu hình user email và name cho git

### 2. Sinh ngày ngẫu nhiên
- Tính tổng số ngày từ 01/01/2024 đến 28/04/2026
- Sinh ngẫu nhiên 136 ngày trong khoảng đó
- Sắp xếp các ngày theo thứ tự tăng dần

### 3. Tạo commit
- Mỗi commit tạo/append dữ liệu vào file ngẫu nhiên
- Sử dụng biến môi trường để set ngày commit:
  ```bash
  GIT_AUTHOR_DATE='2024-01-15 10:30:00' GIT_COMMITTER_DATE='2024-01-15 10:30:00' git commit -m 'message'
  ```

## Cách sử dụng

```bash
cd /opt/testcommit
python3 create_commits.py
```

## Kết quả

- **136 commits** được tạo với ngày ngẫu nhiên
- Kiểm tra bằng: `git log`
- Xem ngày: `git log --format="%ai"`

## Lưu ý

- Script chỉ tạo commits local, chưa push lên remote
- Để push lên GitHub, cần thêm remote và push thủ công
- Các commit có ngày trong quá khứ hoàn toàn hợp lệ với Git