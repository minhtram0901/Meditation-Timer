# Đưa Meditation Timer lên Google Play

## 0. Đã chuẩn bị sẵn trong project
- Capacitor 8, target API 36 (Play bắt buộc từ 31/8/2026) – prepare-android.sh tự nâng lên nếu thấp hơn.
- Workflow **Release AAB (Google Play)**: build file .aab đã ký, versionCode tự tăng mỗi lần chạy.
- Icon thích ứng + splash (assets/), ảnh cửa hàng (store/), chính sách quyền riêng tư (docs/), nội dung cửa hàng (store/listing.md).
- Quyền: chỉ Thông báo + Báo thức chính xác (cho chuông). Dữ liệu chỉ lưu trên máy.

## 1. Đổi applicationId (BẮT BUỘC trước lần upload đầu)
Mở capacitor.config.json, đổi `appId` (đang là app.zenseed.meditation) thành tên của bạn, dạng
`com.tenban.meditation` hoặc `io.github.tenban.meditation`. Không dùng com.example.
**Sau khi đã upload lên Play thì không đổi được nữa.**

## 2. Tạo khóa upload và nạp vào GitHub Secrets (làm 1 lần, trên Termux)
```
pkg install openjdk-21      # nếu không có thì: pkg install openjdk-17
cd ~/meditation-capacitor
keytool -genkeypair -v -keystore upload.jks -alias upload -keyalg RSA -keysize 2048 -validity 10000
base64 -w0 upload.jks | gh secret set ANDROID_KEYSTORE_BASE64
gh secret set ANDROID_KEYSTORE_PASSWORD      # nhập đúng mật khẩu đã đặt khi tạo khóa
gh secret set ANDROID_KEY_ALIAS              # nhập: upload
```
- **Sao lưu upload.jks và mật khẩu** ở nơi an toàn (không gửi vào repo; .gitignore đã chặn *.jks). Mất khóa thì phải xin Google đặt lại.
- Khi tạo app trên Play Console, giữ nguyên **Play App Signing** (mặc định): Google giữ khóa ký chính, bạn chỉ giữ khóa upload.

## 3. Build file AAB
1. Cập nhật `version` trong package.json khi có bản mới (ví dụ 1.0.1).
2. Trên GitHub: Actions → **Release AAB (Google Play)** → Run workflow (hoặc đẩy tag `v1.0.0`).
3. Tải artifact `meditation-play-release`: lấy `app-release.aab` để upload lên Play.
   `app-release.apk` cùng bộ là bản đã ký bằng khóa upload để cài thử.
   Lưu ý: APK ký bằng khóa upload khác chữ ký của bản tải từ Play, nên không cài đè lẫn nhau.

## 4. Tài khoản và Play Console
1. Đăng ký tài khoản nhà phát triển Google Play (phí đăng ký một lần, kèm xác minh danh tính; xem mức phí hiện hành trên Play Console).
2. Tạo app: ngôn ngữ mặc định, tên, "App" (không phải game), miễn phí.
3. Hoàn thành mục **Nội dung ứng dụng** và **Cửa hàng chính** theo store/listing.md.
4. Chính sách quyền riêng tư: đưa repo lên GitHub ở chế độ public (repo không chứa bí mật), Settings → Pages → Deploy from branch → main, thư mục /docs. URL dạng `https://tenban.github.io/tenrepo/privacy-policy.html`. Nhớ thay `EMAIL_LIEN_HE` trong docs/privacy-policy.html bằng email thật.

## 5. Kiểm thử bắt buộc với tài khoản cá nhân mới
Nếu tài khoản cá nhân của bạn tạo sau 13/11/2023, Google yêu cầu **closed test có ít nhất 12 người thử, cùng tham gia liên tục 14 ngày** rồi mới được xin quyền phát hành production. Internal testing không được tính. Tài khoản tổ chức không bị yêu cầu này.
Quy trình: upload AAB lên **Closed testing** → tạo danh sách email người thử → gửi link tham gia → giữ ≥12 người suốt 14 ngày → vào Dashboard bấm xin quyền production. Hãy kiểm tra lại điều kiện hiện hành trong Play Console vì Google có thể đổi.

## 6. Phát hành và cập nhật
- Mỗi lần cập nhật: sửa web/, tăng `version` trong package.json, chạy lại workflow Release AAB và upload AAB mới (versionCode tự tăng).
- Nhật ký ngày thực hành lưu trong dữ liệu app; cập nhật từ Play không làm mất, nhưng gỡ app thì mất (có nút Xuất mã sao lưu trong app).

## 7. Rủi ro cần biết
- **Báo thức chính xác**: Play hạn chế quyền này cho ứng dụng có chức năng cốt lõi cần đúng giờ. App dùng SCHEDULE_EXACT_ALARM (người dùng cấp trong Cài đặt), không dùng USE_EXACT_ALARM vì quyền đó dành cho ứng dụng đồng hồ báo thức/lịch. Có thể bạn phải giải thích lý do khi duyệt (nội dung gợi ý trong store/listing.md).
- Chuông phát qua kênh thông báo nên theo âm lượng thông báo và bị im khi bật Không làm phiền.
- Mình chưa build thử bằng GitHub Actions hay thử trên điện thoại thật. Nếu workflow báo lỗi, gửi log để sửa.
