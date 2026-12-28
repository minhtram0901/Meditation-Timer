#!/usr/bin/env bash
# Chạy sau `npx cap add android`. Biến môi trường tùy chọn:
#   VERSION_CODE, VERSION_NAME            – phiên bản (Play yêu cầu versionCode tăng dần mỗi lần upload)
#   KEYSTORE_PATH, KEYSTORE_PASSWORD, KEY_ALIAS – nếu có, cấu hình ký bản release
set -euo pipefail
cd "$(dirname "$0")/.."

# 1. Quyền cần cho chuông báo thức
python3 - <<'PY'
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
for perm in ('POST_NOTIFICATIONS', 'SCHEDULE_EXACT_ALARM'):
    tag = f'<uses-permission android:name="android.permission.{perm}"'
    if tag not in s:
        s = s.replace('<application', tag + ' />\n    <application', 1)
open(p, 'w', encoding='utf-8').write(s)
PY

# 2. Google Play yêu cầu target API >= 36 (từ 31/8/2026)
python3 - <<'PY'
import re
p = 'android/variables.gradle'
s = open(p, encoding='utf-8').read()
for k in ('compileSdkVersion', 'targetSdkVersion'):
    m = re.search(k + r'\s*=\s*(\d+)', s)
    if m and int(m.group(1)) < 36:
        s = s.replace(m.group(0), f'{k} = 36')
open(p, 'w', encoding='utf-8').write(s)
print([l.strip() for l in s.splitlines() if 'SdkVersion' in l])
PY

# 3. Phiên bản
sed -i -E "s/versionCode[ =]+[0-9]+/versionCode ${VERSION_CODE:-1}/; s/versionName[ =]+\"[^\"]*\"/versionName \"${VERSION_NAME:-1.0.0}\"/" android/app/build.gradle
grep -nE "versionCode|versionName" android/app/build.gradle

# 4. Icon + splash từ assets/ (không làm hỏng build nếu bước này lỗi)
npx --yes @capacitor/assets generate --android || echo "::warning::Không sinh được icon/splash, dùng icon mặc định"

# 5. Cấu hình ký bản release (chỉ khi có khóa)
if [ -n "${KEYSTORE_PATH:-}" ]; then
cat >> android/app/build.gradle <<'GRADLE'

// --- Ký bản release (do CI thêm) ---
android {
    signingConfigs {
        release {
            storeFile file(System.getenv("KEYSTORE_PATH"))
            storePassword System.getenv("KEYSTORE_PASSWORD")
            keyAlias System.getenv("KEY_ALIAS")
            keyPassword System.getenv("KEYSTORE_PASSWORD")
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release
        }
    }
}
GRADLE
fi
