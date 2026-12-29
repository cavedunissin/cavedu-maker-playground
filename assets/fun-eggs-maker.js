/* CAVEDU Maker per-lab mischievous easter eggs (daily batches).
   Loaded by assets/lab.js on labs/*.html pages only.
   A lab counts as done only when its entry below exists AND its button
   was verified to trigger on the public page. Effects are reversible /
   auto-reverting and never touch lab state. Button mounts in its own row
   under .labhero so mobile header buttons stay horizontal. */
(() => {
  if (new URLSearchParams(location.search).get('embed') === '1') return;
  const slug = (location.pathname.split('/').pop() || '').replace(/\.html$/, '');

  // Batch 2026-12-25: Maker catalog #1-25. Themes rotate per lab
  // (duck fall / boom / Saint-Seiya-style cloth / Iron-Man-style HUD /
  // neon / jelly / particle rain) — not one gag repeated.
  const EGGS = {
    'four-bar-linkage': { label: '🌀 四連桿大迴旋', sound: 'boing', effect: 'spin', quote: '曲柄轉一圈、搖桿晃一晃！桿長改一公分，軌跡整個變臉 🌀⚙️' },
    'gear-ratio-torque': { label: '✨ 齒輪聖衣著裝', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！減速聖衣著裝，轉速換扭力、快與力只能換 ✨⚙️' },
    'cam-follower': { label: '🍮 凸輪果凍升降', sound: 'boing', effect: 'jelly', quote: '凸輪轉、從動件ㄉㄨㄞ ㄉㄨㄞ 上下跳！旋轉變升降就是這麼樸實 🍮🥚' },
    'pulley-system': { label: '🪢 省力不省功鴨子雨', sound: 'quack', effect: 'rain', glyphs: ['🦆', '🪢', '⚙️', '✨'], quote: '滑輪省一半力、繩子拉兩倍長！鴨子雨下完，功一焦耳都沒少 🪢🦆' },
    'spring-launcher': { label: '💥 彈簧發射大爆發', sound: 'boom', effect: 'boom', quote: '砰！彈簧壓越緊射越遠，安全距離也要一起算（卡通版，馬上復原）💥🚀' },
    'truss-load': { label: '🏗️ 桁架載重大搖晃', sound: 'boom', effect: 'shake', quote: '斜撐才是主角！拿掉斜撐的桁架搖給你看，三角形為什麼穩 🏗️🔺' },
    'led-resistor': { label: '💡 LED 霓虹全開', sound: 'laser', effect: 'neon', quote: '電阻算對，霓虹全開也不燒！沒有限流電阻的 LED 亮一次就退休 💡🌈' },
    'series-parallel': { label: '🦆 一顆壞掉全串跌倒', sound: 'fall', effect: 'fall', quote: '串聯一顆壞掉全串熄燈，鴨子跟著跌倒！並聯才有各亮各的本錢 🦆💡' },
    'voltage-divider-sensor': { label: '🦾 感測器掃描 HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：分壓掃描完成，光線和溫度都變成電壓讀進來了！' },
    'pwm-dimming': { label: '💡 PWM 光點雨', sound: 'chime', effect: 'rain', glyphs: ['💡', '✨', '🦆', '🔆'], quote: '開開關關騙眼睛！佔空比拉高，光點雨就下得密一點 💡👀' },
    'battery-runtime': { label: '🦆 沒電鴨子跌倒', sound: 'fall', effect: 'fall', quote: 'mAh 看起來很大，電壓和負載一算就現形！鴨子沒電跌倒啦 🦆🔋' },
    'short-circuit-protection': { label: '💥 短路大爆炸', sound: 'boom', effect: 'boom', quote: '砰！短路電流衝上天，保險絲先犧牲救全家（卡通版，馬上復原）💥🧯' },
    'ultrasonic-blind-zone': { label: '🦾 超音波雷達 HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：雷達掃描完成，太近的盲區已標記，量不到的地方最危險！' },
    'threshold-hysteresis': { label: '🚪 門檻抖動大搖晃', sound: 'boom', effect: 'shake', quote: '沒有遲滯的開關在門檻邊抖個不停！加一段死區，世界安靜了 🚪〰️' },
    'pid-control': { label: '🌀 PID 調參大迴旋', sound: 'boing', effect: 'spin', quote: 'Kp 太大震盪、Ki 太大 overshoot！轉一圈回來，調參不是玄學 🌀🎛️' },
    'servo-angle': { label: '✨ 伺服手臂聖衣著裝', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！脈寬聖衣著裝，0.5ms 到 2.5ms 角度乖乖聽話 ✨🦾' },
    'h-bridge-motor': { label: '💥 H 橋四開關大爆炸', sound: 'boom', effect: 'boom', quote: '砰！同一側上下開關全開就是短路直通，H 橋先炸給你看（卡通版）💥🔀' },
    'open-vs-closed-loop': { label: '🦆 擾動鴨子跌倒', sound: 'fall', effect: 'fall', quote: '開迴路被擾動一推就跌倒還不知道！閉迴路至少會自己爬起來 🦆🔁' },
    'tolerance-fit': { label: '🍮 公差果凍塞不進去', sound: 'boing', effect: 'jelly', quote: '太緊塞不進、太鬆晃不停！公差果凍ㄉㄨㄞ 兩下，配合要留剛剛好 🍮📏' },
    'laser-kerf': { label: '🔦 雷射霓虹切割秀', sound: 'laser', effect: 'neon', quote: '切縫會吃掉尺寸！Kerf 先補回去，卡榫才不會鬆到掉下來 🔦🌈' },
    'print-orientation': { label: '🖨️ 層紋鴨子雨', sound: 'quack', effect: 'rain', glyphs: ['🖨️', '🦆', '🧵', '✨'], quote: '印得出來不等於堅固！層紋方向選錯，鴨子雨一淋就分層 🖨️🦆' },
    'material-selection': { label: '✨ 材料聖衣著裝', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！材料聖衣著裝，最硬的不一定最好，合用才是王道 ✨🧱' },
    'box-net-design': { label: '📦 展開圖大迴旋', sound: 'boing', effect: 'spin', quote: '盒子不只是六個面！展開圖轉一圈，黏貼邊和摺線全現形 📦🌀' },
    'bom-cost': { label: '💸 BOM 金幣雨', sound: 'chime', effect: 'rain', glyphs: ['🪙', '💸', '🦆', '🧾'], quote: '材料費只是冰山！金幣雨下的是運費、耗損和你沒算到的螺絲 💸🧾' },
    'ergonomics-size': { label: '🍮 人因果凍手', sound: 'boing', effect: 'jelly', quote: '手的大小決定設計！握把ㄉㄨㄞ 成果凍，太大太小都握不住 🍮✋' },
    // Batch 2026-12-26: Maker catalog #26-36 + standalone adc-dac, origami-miura.
    'accessible-switch': { label: '🍮 大按鈕果凍按壓', sound: 'boing', effect: 'jelly', quote: '按鈕做大、力道放輕！果凍按下去ㄉㄨㄞ 一聲，每個人都按得到 🍮🔘' },
    'poka-yoke': { label: '🧩 裝反裝不進去大搖晃', sound: 'boom', effect: 'shake', quote: '搖也搖不進去就對了！防呆不是罵使用者，是讓錯誤根本裝不進去 🧩🚫' },
    'prototype-ab': { label: '🌀 A/B 版本大迴旋', sound: 'boing', effect: 'spin', quote: 'A 版 B 版轉一圈！別用感覺選版本，讓數據轉出贏家 🌀📊' },
    'user-testing': { label: '👀 觀察筆記雨', sound: 'chime', effect: 'rain', glyphs: ['👀', '📝', '🦆', '✨'], quote: '別問他喜不喜歡，看他卡在哪！觀察筆記下成雨，問題自己現形 👀📝' },
    'repairable-design': { label: '✨ 維修聖衣著裝', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！螺絲聖衣著裝，拆得開、換得到，才用得久 ✨🪛' },
    'desktop-car': { label: '🦾 桌面小車 HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：小車全系統掃描完成，馬達、電池、感測器一起算才不會翻車！' },
    'auto-watering': { label: '💧 自動澆水雨', sound: 'quack', effect: 'rain', glyphs: ['💧', '🌱', '🦆', '✨'], quote: '下雨啦！但水量要算、電也要算，澆太多根會爛、澆太少葉會垂 💧🌱' },
    'bridge-budget': { label: '🦆 載重鴨子跌倒', sound: 'fall', effect: 'fall', quote: '便宜又載重才是王道！鴨子一站上去就跌倒的橋，預算再省也沒用 🦆🌉' },
    'tiny-house-energy': { label: '🏠 小屋霓虹夜燈', sound: 'laser', effect: 'neon', quote: '白天存電、晚上亮燈！霓虹全開之前，先算電池撐不撐得到天亮 🏠🌙' },
    'scrap-reuse': { label: '♻️ 廢料變寶大迴旋', sound: 'boing', effect: 'spin', quote: '轉一圈變新品！廢料不是垃圾，是放錯位置的材料 ♻️🌀' },
    'project-showcase': { label: '🎉 掌聲大爆發', sound: 'boom', effect: 'boom', quote: '砰！好作品也要講得好，掌聲大爆發之前先把故事講順（卡通版）🎉🎤' },
    'adc-dac': { label: '〰️ 波形霓虹翻譯秀', sound: 'laser', effect: 'neon', quote: '類比進、數位出！取樣太慢波形就變臉，翻譯官也要跟上速度 〰️🌈' },
    'origami-miura': { label: '🌊 富岡義勇羽織配色', sound: 'cloth', effect: 'cloth', quote: '彩蛋：摺紙面換上富岡義勇的羽織——左半深紅素色、右半綠黃龜甲紋。幾何摺紋配幾何紋樣，剛剛好 🌊' }
  };

  const egg = EGGS[slug];
  if (!egg || document.querySelector('.maker-fun-egg-btn')) return;

  const st = document.createElement('style');
  st.textContent =
    '.maker-fun-egg-row{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}' +
    '.maker-fun-egg-btn{white-space:nowrap;flex:none;display:inline-flex;align-items:center;gap:6px;padding:6px 14px;border-radius:999px;background:rgba(15,23,42,.92);border:2px solid rgba(250,204,21,.65);color:#fef08a;font:700 13px "Noto Sans TC",sans-serif;cursor:pointer;transition:transform .15s,background .15s}' +
    '.maker-fun-egg-btn:hover{transform:translateY(-1px)}' +
    '.maker-fun-egg-btn.active{background:linear-gradient(135deg,#b45309,#facc15);color:#1c1917;border-color:#fef08a}' +
    '.maker-fun-toast{position:fixed;right:18px;bottom:24px;z-index:10000;max-width:min(340px,88vw);padding:11px 16px;border-radius:12px;background:#1e1330;border:1.5px solid #fbbf24;color:#ffffff;font-size:13.5px;font-weight:600;line-height:1.5;box-shadow:0 12px 32px rgba(0,0,0,.55);opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .18s,transform .18s}' +
    '.maker-fun-toast.show{opacity:1;transform:translateY(0)}' +
    '.maker-fun-particle{position:fixed;top:-28px;z-index:9998;pointer-events:none;font-size:22px;animation:maker-fun-fall 3s linear forwards}' +
    '@keyframes maker-fun-fall{to{transform:translateY(105vh) rotate(360deg);opacity:.2}}' +
    'body.maker-fun-neon canvas{filter:hue-rotate(155deg) saturate(1.5) contrast(1.08)}' +
    '.maker-fun-fall{animation:maker-fun-fallover 1.9s ease-in-out}' +
    '@keyframes maker-fun-fallover{0%{transform:rotate(0)}18%{transform:rotate(-7deg) translateY(4px)}32%{transform:rotate(72deg) translateY(26px)}55%{transform:rotate(78deg) translateY(30px)}72%{transform:rotate(-6deg)}86%{transform:rotate(3deg)}100%{transform:rotate(0)}}' +
    '.maker-fun-shake{animation:maker-fun-shake .7s ease-in-out}' +
    '@keyframes maker-fun-shake{0%,100%{transform:translate(0)}15%{transform:translate(-9px,5px) rotate(-1.2deg)}30%{transform:translate(8px,-6px) rotate(1.2deg)}45%{transform:translate(-7px,-4px)}60%{transform:translate(6px,5px)}78%{transform:translate(-3px,2px)}}' +
    '.maker-fun-jelly{animation:maker-fun-jelly .9s ease-in-out}' +
    '@keyframes maker-fun-jelly{0%,100%{transform:scale(1,1)}25%{transform:scale(1.04,.94)}50%{transform:scale(.96,1.05)}75%{transform:scale(1.02,.98)}}' +
    '.maker-fun-spin{animation:maker-fun-spin 1.1s ease-in-out}' +
    '@keyframes maker-fun-spin{0%{transform:rotate(0) scale(1)}55%{transform:rotate(300deg) scale(1.03)}100%{transform:rotate(360deg) scale(1)}}' +
    '.maker-fun-flash{position:fixed;inset:0;z-index:9997;pointer-events:none;background:radial-gradient(circle at 50% 45%,rgba(254,240,138,.95),rgba(249,115,22,.55) 42%,transparent 72%);animation:maker-fun-flash .65s ease-out forwards}' +
    '@keyframes maker-fun-flash{from{opacity:1}to{opacity:0}}' +
    '.maker-fun-bang{position:fixed;left:50%;top:42%;z-index:9999;pointer-events:none;font-size:96px;transform:translate(-50%,-50%);animation:maker-fun-pop .9s ease-out forwards}' +
    '@keyframes maker-fun-pop{0%{transform:translate(-50%,-50%) scale(.3);opacity:0}35%{opacity:1}100%{transform:translate(-50%,-58%) scale(1.5) rotate(10deg);opacity:0}}' +
    '.maker-fun-cloth-piece{position:fixed;z-index:9999;pointer-events:none;font-size:34px;filter:drop-shadow(0 0 10px gold);transition:all .85s cubic-bezier(.2,.9,.25,1.2)}' +
    '.maker-fun-cosmos{position:fixed;inset:0;z-index:9996;pointer-events:none;background:radial-gradient(circle at 50% 45%,rgba(250,204,21,.38),rgba(30,27,75,.35) 55%,transparent 78%);animation:maker-fun-flash 1.6s ease-out forwards}' +
    '.maker-fun-hud{position:fixed;inset:12px;z-index:9996;pointer-events:none;border:2px solid rgba(56,189,248,.75);border-radius:18px;box-shadow:inset 0 0 60px rgba(56,189,248,.25);color:#0284c7;font:700 13px monospace;padding:14px}' +
    '.maker-fun-reactor{position:fixed;left:50%;top:44%;z-index:9999;pointer-events:none;width:74px;height:74px;margin:-37px;border-radius:50%;background:radial-gradient(circle,#fff 0 18%,#bae6fd 32%,#0284c7 58%,transparent 72%);box-shadow:0 0 42px 14px rgba(56,189,248,.8);animation:maker-fun-pop 1.5s ease-out forwards}';
  document.head.append(st);

  const row = document.createElement('div');
  row.className = 'maker-fun-egg-row';
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'maker-fun-egg-btn';
  btn.textContent = egg.label;
  btn.title = '惡趣味小彩蛋（可復原，不影響實驗）';
  row.append(btn);
  const hero = document.querySelector('.labhero');
  if (hero && hero.parentNode) hero.after(row);
  else (document.querySelector('main') || document.body).prepend(row);

  const toast = document.createElement('div');
  toast.className = 'maker-fun-toast';
  toast.setAttribute('role', 'status');
  document.body.append(toast);
  let toastTimer = null;
  function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 3600);
  }

  let audioCtx = null;
  function tone(type, f0, f1, dur, gainVal, delay) {
    const t0 = audioCtx.currentTime + (delay || 0);
    const osc = audioCtx.createOscillator();
    const g = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(f0, t0);
    osc.frequency.exponentialRampToValueAtTime(Math.max(f1, 1), t0 + dur);
    g.gain.setValueAtTime(gainVal, t0);
    g.gain.exponentialRampToValueAtTime(0.001, t0 + dur + 0.02);
    osc.connect(g).connect(audioCtx.destination);
    osc.start(t0);
    osc.stop(t0 + dur + 0.04);
  }
  function playSound(kind) {
    try {
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      if (kind === 'quack') { tone('sawtooth', 340, 190, 0.11, 0.13, 0); tone('sawtooth', 340, 190, 0.11, 0.13, 0.15); }
      else if (kind === 'boom') tone('sine', 160, 38, 0.48, 0.3, 0);
      else if (kind === 'fall') { tone('triangle', 620, 140, 0.44, 0.15, 0); tone('sawtooth', 340, 190, 0.11, 0.12, 0.62); }
      else if (kind === 'cloth') [392, 523.25, 659.25, 783.99, 1046.5, 1318.5].forEach((f, i) => tone('triangle', f, f, 0.32, 0.13, i * 0.11));
      else if (kind === 'power') tone('sawtooth', 90, 720, 0.6, 0.1, 0);
      else if (kind === 'laser') tone('triangle', 880, 160, 0.24, 0.14, 0);
      else if (kind === 'boing') tone('sine', 180, 520, 0.2, 0.17, 0);
      else [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => tone('sine', f, f, 0.24, 0.11, i * 0.08));
    } catch (_) {}
  }

  function spawnParticle(glyphs) {
    const el = document.createElement('span');
    el.className = 'maker-fun-particle';
    el.textContent = glyphs[Math.floor(Math.random() * glyphs.length)];
    el.style.left = Math.random() * 94 + 2 + 'vw';
    el.style.animationDuration = 2.2 + Math.random() * 1.6 + 's';
    document.body.append(el);
    setTimeout(() => el.remove(), 4000);
  }

  let active = false;
  let rainTimer = null;
  btn.addEventListener('click', () => {
    const stage = document.querySelector('.panel') || document.querySelector('.ed-desk') || document.querySelector('canvas');
    playSound(egg.sound);

    if (egg.effect === 'boom' || egg.effect === 'fall' || egg.effect === 'shake' || egg.effect === 'jelly' || egg.effect === 'spin') {
      showToast(egg.quote);
      if (stage) {
        const cls = egg.effect === 'fall' ? 'maker-fun-fall'
          : egg.effect === 'jelly' ? 'maker-fun-jelly'
          : egg.effect === 'spin' ? 'maker-fun-spin' : 'maker-fun-shake';
        stage.classList.remove(cls);
        void stage.offsetWidth;
        stage.classList.add(cls);
        setTimeout(() => stage.classList.remove(cls), 2000);
      }
      if (egg.effect === 'boom') {
        const flash = document.createElement('div');
        flash.className = 'maker-fun-flash';
        const bang = document.createElement('div');
        bang.className = 'maker-fun-bang';
        bang.textContent = '💥';
        document.body.append(flash, bang);
        setTimeout(() => { flash.remove(); bang.remove(); }, 950);
        for (let i = 0; i < 10; i++) setTimeout(() => spawnParticle(['💥', '✨', '🦆', '⭐']), i * 70);
      }
      return;
    }

    active = !active;
    btn.classList.toggle('active', active);
    window.dispatchEvent(new CustomEvent('cavedu-egg', { detail: { slug, active } }));
    showToast(active ? egg.quote : '已恢復正常嚴肅科學家模式 🔬');

    if (egg.effect === 'neon') {
      document.body.classList.toggle('maker-fun-neon', active);
    } else if (egg.effect === 'rain') {
      clearInterval(rainTimer);
      if (active) {
        const glyphs = egg.glyphs || ['🦆', '✨', '⭐'];
        for (let i = 0; i < 10; i++) setTimeout(() => spawnParticle(glyphs), i * 90);
        rainTimer = setInterval(() => spawnParticle(glyphs), 450);
        setTimeout(() => { clearInterval(rainTimer); if (active) btn.click(); }, 6000);
      }
    } else if (active && egg.effect === 'cloth') {
      const glow = document.createElement('div');
      glow.className = 'maker-fun-cosmos';
      document.body.append(glow);
      setTimeout(() => glow.remove(), 1700);
      ['🪖', '🛡️', '⚜️', '✨', '👑', '🥾', '🧤', '⭐'].forEach((glyph, i) => {
        const el = document.createElement('span');
        el.className = 'maker-fun-cloth-piece';
        el.textContent = glyph;
        const ang = i / 8 * Math.PI * 2;
        el.style.left = 50 + Math.cos(ang) * 44 + 'vw';
        el.style.top = 45 + Math.sin(ang) * 40 + 'vh';
        document.body.append(el);
        requestAnimationFrame(() => {
          el.style.left = 50 + Math.cos(ang) * 7 + 'vw';
          el.style.top = 45 + Math.sin(ang) * 8 + 'vh';
          el.style.transform = 'scale(1.35) rotate(360deg)';
        });
        setTimeout(() => { el.style.opacity = '0'; }, 1050);
        setTimeout(() => el.remove(), 1500);
      });
    } else if (active && egg.effect === 'ironman') {
      const hud = document.createElement('div');
      hud.className = 'maker-fun-hud';
      hud.textContent = 'J.A.R.V.I.S. // ARC REACTOR 100% // TARGET LOCK';
      const reactor = document.createElement('div');
      reactor.className = 'maker-fun-reactor';
      document.body.append(hud, reactor);
      setTimeout(() => { hud.remove(); reactor.remove(); }, 2600);
    }
  });
})();
