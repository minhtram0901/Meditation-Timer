/* Cầu nối Android: @capacitor/local-notifications đặt báo thức chính xác (AlarmManager),
 * nên chuông vẫn kêu khi khóa màn hình / Doze.
 * Mỗi (bộ chuông x loại chuông) có 1 notification channel riêng, âm thanh ở res/raw/bell_<bộ>_<loại>.wav.
 * Âm thanh của channel chỉ đặt được lúc tạo → đổi file chuông thì gỡ app rồi cài lại. */
const Native = (() => {
  const LN = () => window.Capacitor.Plugins.LocalNotifications;
  const PRESETS = ['bowl', 'temple', 'chime', 'gong'];
  const TYPES = ['start', 'end', 'next', 'complete'];
  const TEXT = {
    start: ['Meditation begins', 'Session 1'],
    end: ['Session ended', 'Gently return.'],
    next: ['Next session begins', 'Settle in.'],
    complete: ['Practice complete', 'Well done!'],
  };

  async function init() {
    const ln = LN();
    let p = await ln.checkPermissions();
    if (p.display !== 'granted') p = await ln.requestPermissions();   // Android 13+: POST_NOTIFICATIONS
    try {                                                              // Android 12+: báo thức chính xác
      const ex = await ln.checkExactNotificationSetting();
      if (ex.exact_alarm !== 'granted') await ln.changeExactNotificationSetting();
    } catch (e) {}
    for (const pr of PRESETS) for (const t of TYPES) {
      const id = 'bell_' + pr + '_' + t;
      await ln.createChannel({ id, name: 'Bell ' + pr + ': ' + t, importance: 5, sound: id + '.wav', vibration: false, visibility: 1 });
    }
    await ln.createChannel({ id: 'bell_silent', name: 'Meditation (silent)', importance: 2, vibration: false });
  }

  async function cancel() {
    const ln = LN();
    const p = await ln.getPending();
    if (p.notifications.length) await ln.cancel({ notifications: p.notifications.map((n) => ({ id: n.id })) });
  }

  // Đặt báo thức cho mọi chuông còn lại, tính từ `from` giây đã trôi qua.
  async function schedule(s, from, soundOn, preset) {
    await cancel();
    const base = Date.now() - from * 1000;   // thời điểm thực tương ứng elapsed = 0
    const list = [];
    s.bells.forEach((b, i) => {
      if (b.at < from - 0.05) return;        // chuông đã qua
      list.push({
        id: 100 + i,
        title: TEXT[b.type][0],
        body: TEXT[b.type][1],
        channelId: soundOn ? 'bell_' + preset + '_' + b.type : 'bell_silent',
        schedule: { at: new Date(Math.max(base + b.at * 1000, Date.now() + 600)), allowWhileIdle: true },
      });
    });
    if (list.length) await LN().schedule({ notifications: list });
  }

  return { init, schedule, cancel };
})();
