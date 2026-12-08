# Kho thiên văn dùng chung (v1)

Nguồn dữ liệu: `astronomy-catalog.v1.json`. URL public khi PR được triển khai:
`/adventure/astronomy-catalog.v1.json`. Tên định danh (key trong `records`)
ổn định; thay câu dịch không cần đổi ID. Consumer chỉ đọc schemaVersion hỗ
trợ, và phải giữ tính năng chính hoạt động khi dữ liệu không tải được. Bản đầu
cung cấp tiếng Việt, không giả lập bản dịch EN/FR.

Mỗi mục xác định loại, phạm vi (trong hoặc ngoài Hệ Mặt Trời), mức bằng chứng,
nguồn và mối quan hệ mẹ–con khi có. `dates` phân biệt ngày xảy ra, ngày tìm
thấy/quan sát và ngày công bố. Ví dụ cần giữ mục nhóm hố đen Gaia là bản phát
hành danh mục, không phải một hố đen vừa hình thành; bão địa từ thuộc sự kiện
chứ không phải vật thể.

`gameProfiles` là giao kèo gameplay không theo tỷ lệ thật, riêng với dữ kiện
khoa học. Card thật + mô hình trò chơi là hai lớp. Không suy ra độ hút từ độ
sáng, không làm sao nổ vì tàu đến gần. Bài tập chọn lối sau Stardust Flap
đọc trực tiếp hai mục đầu, không làm thay đổi chế độ tính điểm hoặc vòng tập
vỗ cánh. TDE xảy ra ngoài Hệ Mặt Trời, và phần thử ghi rõ đây là minh họa.
Khi đưa các hồ sơ quỹ đạo vào Solar System Voyage, không dùng Mặt Trăng đích
như vật cản, chỉ tăng số mặt trăng khi đã có đường dự báo và lối an toàn.

Kiểm tra render: `python3 tools/publish_astronomy.py`, rồi
`python3 -m http.server -d site 8000`; mở
`/vi/adventure/games/stardust-flap/` và thử mục “Trạm quan sát tự chọn”.
