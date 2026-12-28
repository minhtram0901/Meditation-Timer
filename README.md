# Meditation Timer – Android (Capacitor)

Yêu cầu: Node.js (bản LTS), JDK 21, Android Studio (có Android SDK). Cần Internet khi build.

```
npm install
npm run prep
npx cap add android        # chỉ chạy 1 lần
npm run apk                # = prep + chép chuông + cap sync + gradle assembleDebug
```
APK: `android/app/build/outputs/apk/debug/app-debug.apk` → chép sang điện thoại và cài
(bật "Cho phép cài từ nguồn không xác định"). Hoặc `npx cap open android` rồi Run trên máy thật.

Lần chạy đầu: cấp quyền Thông báo và "Báo thức & lời nhắc" (Android 12+) khi app hỏi.
Sửa giao diện/logic ở thư mục `web/`, rồi chạy lại `npm run apk`.

Chọn chuông: 4 bộ (Singing Bowl, Temple Bell, Crystal Chime, Soft Gong) x 4 loại chuông = 16 file
native-sounds/bell_<bộ>_<loại>.wav. Nút "Nghe thử" phát thử ngay trong app.

Cách hoạt động: chuông là báo thức hệ thống (AlarmManager) kèm âm thanh riêng
(native-sounds/*.wav → res/raw), nên vẫn kêu khi khóa màn hình. Chuông phát qua luồng
THÔNG BÁO → âm lượng theo nút Thông báo của máy; chế độ Không làm phiền sẽ làm im chuông.
Thanh trượt âm lượng bị ẩn ở bản Android; công tắc "Chuông" vẫn hoạt động.
Nếu cập nhật từ bản APK cũ: gỡ app cũ rồi cài lại để Android nạp các channel âm thanh mới.

Theo dõi ngày thực hành: mỗi ngày hoàn thành thiền (xong ít nhất 1 lần thiền) cây lớn thêm 1 điểm,
đủ 730 điểm (~2 năm) = cổ thụ; mỗi ngày bỏ lỡ cây mất 1 điểm. Nhật ký lưu trong bộ nhớ app
(xóa dữ liệu app hoặc gỡ app sẽ mất nhật ký).

Sao lưu nhật ký: mở mục "Sao lưu / khôi phục nhật ký" ở màn hình đầu → XUẤT để lấy mã văn bản ngắn,
lưu mã ở nơi an toàn; trên máy mới dán mã vào ô rồi bấm NHẬP (gộp thêm ngày, không xóa dữ liệu hiện có).

Build trên GitHub Actions (không cần máy tính): đẩy thư mục này lên một repo GitHub, workflow
.github/workflows/build-apk.yml tự sinh chuông, build và đưa app-debug.apk vào mục Artifacts của lần chạy.

Xem PLAY_PUBLISHING.md để đưa app lên Google Play (bản release có ký, icon, chính sách quyền riêng tư).
