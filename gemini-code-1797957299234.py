html_content = r'''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>THE LAST FREQUENCY — Mobile Psychological Horror</title>
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap');

    :root {
      --bg-deep: #05070a;
      --panel-bg: rgba(10, 15, 22, 0.94);
      --accent-teal: #2dd4bf;
      --accent-amber: #f59e0b;
      --accent-crimson: #ef4444;
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
      user-select: none;
    }

    html, body {
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      background-color: var(--bg-deep);
      color: #e2e8f0;
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      overflow: hidden;
    }

    .font-mono-tech {
      font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
    }

    /* Mobile shell frame on desktop, full viewport on mobile */
    #app-shell {
      width: 100%;
      height: 100%;
      max-width: 520px;
      margin: 0 auto;
      position: relative;
      display: flex;
      flex-direction: column;
      background: #06090e;
      box-shadow: 0 0 60px rgba(0, 0, 0, 0.9), 0 0 1px rgba(45, 212, 191, 0.25);
      overflow: hidden;
    }

    /* Subtle CRT scanlines */
    .scanlines::after {
      content: "";
      position: absolute;
      inset: 0;
      background: repeating-linear-gradient(
        0deg,
        rgba(0, 0, 0, 0.14) 0px,
        rgba(0, 0, 0, 0.14) 1px,
        transparent 1px,
        transparent 3px
      );
      pointer-events: none;
      z-index: 15;
    }

    @keyframes glitchShake {
      0%, 100% { transform: translate(0, 0); filter: none; }
      20% { transform: translate(-3px, 2px); filter: hue-rotate(25deg) contrast(1.4); }
      40% { transform: translate(3px, -2px); filter: invert(0.1) contrast(1.6); }
      60% { transform: translate(-2px, -1px); filter: saturate(2); }
      80% { transform: translate(2px, 1px); filter: none; }
    }

    .glitch-active {
      animation: glitchShake 0.28s linear infinite;
    }

    @keyframes pulseDanger {
      0%, 100% { box-shadow: inset 0 0 28px rgba(239, 68, 68, 0.15); }
      50% { box-shadow: inset 0 0 70px rgba(239, 68, 68, 0.55); }
    }

    .danger-vignette {
      animation: pulseDanger 0.85s ease-in-out infinite;
    }

    /* Custom scrollbar for drawers */
    .custom-scroll::-webkit-scrollbar {
      width: 4px;
    }
    .custom-scroll::-webkit-scrollbar-track {
      background: rgba(15, 23, 42, 0.5);
    }
    .custom-scroll::-webkit-scrollbar-thumb {
      background: rgba(45, 212, 191, 0.35);
      border-radius: 999px;
    }

    input[type="range"].radio-slider {
      -webkit-appearance: none;
      appearance: none;
      width: 100%;
      height: 10px;
      background: linear-gradient(90deg, #0f172a, #1e293b);
      border-radius: 999px;
      border: 1px solid rgba(45, 212, 191, 0.3);
      outline: none;
    }
    input[type="range"].radio-slider::-webkit-slider-thumb {
      -webkit-appearance: none;
      appearance: none;
      width: 26px;
      height: 26px;
      border-radius: 50%;
      background: #2dd4bf;
      border: 3px solid #042f2e;
      box-shadow: 0 0 14px rgba(45, 212, 191, 0.8);
      cursor: pointer;
    }

    .hotspot-btn {
      transition: transform 0.15s ease, background-color 0.2s ease, border-color 0.2s ease;
    }
    .hotspot-btn:active {
      transform: scale(0.95);
    }
  </style>
</head>
<body>
  <div id="app-shell" class="scanlines">
    <!-- TOP HUD -->
    <header id="top-hud" class="relative z-20 flex items-center justify-between px-3 py-2 bg-slate-950/90 border-b border-slate-800/80 shrink-0">
      <div class="min-w-0 flex-1 pr-2">
        <div class="flex items-center gap-1.5">
          <span id="hud-chapter" class="font-mono-tech text-[10px] font-bold px-1.5 py-0.5 rounded bg-teal-950/80 text-teal-300 border border-teal-800/60">CH01</span>
          <span id="hud-location" class="text-xs font-semibold text-slate-200 truncate">Bến tàu Blackmoor</span>
        </div>
        <p id="hud-quest" class="text-[11px] text-amber-300/90 truncate mt-0.5">Q001: Đến đảo và tìm nguồn tín hiệu</p>
      </div>
      <div class="flex items-center gap-1.5 shrink-0">
        <div id="hud-threat-badge" class="hidden items-center gap-1 px-2 py-1 rounded bg-red-950/80 border border-red-700/70 text-[10px] font-mono-tech text-red-300">
          <span class="w-1.5 h-1.5 rounded-full bg-red-500 animate-ping"></span>
          <span id="hud-bpm">118 BPM</span>
        </div>
        <button id="btn-mute" type="button" class="w-8 h-8 rounded-lg bg-slate-900 border border-slate-700/80 flex items-center justify-center text-slate-300 hover:text-teal-300 text-sm" title="Bật/Tắt âm thanh">
          🔊
        </button>
        <button id="btn-menu" type="button" class="w-8 h-8 rounded-lg bg-slate-900 border border-slate-700/80 flex items-center justify-center text-slate-300 hover:text-teal-300 text-sm" title="Menu & Lưu game">
          ☰
        </button>
      </div>
    </header>

    <!-- FIRST-PERSON VIEWPORT -->
    <main id="viewport-wrap" class="relative flex-1 min-h-0 overflow-hidden bg-black">
      <canvas id="scene-canvas" class="block w-full h-full touch-none"></canvas>

      <!-- Danger Vignette Overlay -->
      <div id="danger-overlay" class="pointer-events-none absolute inset-0 z-10 hidden danger-vignette"></div>

      <!-- Top-left mini status pills -->
      <div class="absolute top-2.5 left-2.5 z-20 flex flex-wrap gap-1.5 pointer-events-none">
        <span id="pill-flashlight" class="font-mono-tech text-[10px] px-2 py-0.5 rounded-full bg-slate-950/75 border border-slate-700/70 text-slate-300">🔦 Tắt</span>
        <span id="pill-secrets" class="font-mono-tech text-[10px] px-2 py-0.5 rounded-full bg-slate-950/75 border border-slate-700/70 text-teal-300">📂 Bí mật: 0/12</span>
        <span id="pill-stealth" class="hidden font-mono-tech text-[10px] px-2 py-0.5 rounded-full bg-emerald-950/90 border border-emerald-500/70 text-emerald-300">👁 ĐANG ẨN NẤP</span>
      </div>

      <!-- Stealth Encounter Bar (Active when Operator hunts) -->
      <div id="stealth-panel" class="hidden absolute top-11 left-3 right-3 z-[25] bg-red-950/90 border border-red-500/70 rounded-xl p-2.5 backdrop-blur-md">
        <div class="flex items-center justify-between text-[11px] font-mono-tech text-red-200 mb-1.5">
          <span>⚠ THE OPERATOR ĐANG ĐẾN GẦN</span>
          <span id="stealth-timer">10.0s</span>
        </div>
        <div class="w-full h-2 bg-slate-950 rounded-full overflow-hidden border border-red-800/80 mb-1.5">
          <div id="stealth-detect-bar" class="h-full bg-gradient-to-r from-amber-400 to-red-500 transition-all duration-100" style="width: 15%"></div>
        </div>
        <p id="stealth-hint" class="text-[11px] text-red-100/90">Tắt đèn pin và nhấn <b>Ẩn nấp</b> để không bị phát hiện!</p>
      </div>

      <!-- Interactive Hotspots Layer (Scene actions) -->
      <div id="hotspots-container" class="absolute inset-x-0 bottom-24 z-20 px-3 flex flex-wrap justify-center gap-2 pointer-events-auto">
        <!-- Dynamically populated action pills -->
      </div>

      <!-- Dialogue / Narrative Subtitle Box -->
      <div id="dialogue-box" class="absolute inset-x-2.5 bottom-2.5 z-20 bg-slate-950/90 border border-slate-700/80 rounded-xl px-3 py-2.5 backdrop-blur-md shadow-lg">
        <div class="flex items-center justify-between gap-2 mb-0.5">
          <span id="dialogue-speaker" class="font-mono-tech text-[11px] font-bold tracking-wider uppercase text-teal-400">HỆ THỐNG</span>
          <span id="dialogue-hint" class="text-[10px] text-slate-400">Chạm cảnh để soi đèn pin</span>
        </div>
        <p id="dialogue-text" class="text-xs sm:text-[13px] leading-relaxed text-slate-100">
          Chạm vào màn hình để bắt đầu chuyến hành trình đến đảo Blackmoor...
        </p>
      </div>

      <!-- Toast notification -->
      <div id="toast-box" class="pointer-events-none fixed top-14 left-1/2 -translate-x-1/2 z-50 opacity-0 transition-opacity duration-300 bg-teal-950/95 border border-teal-400/70 text-teal-100 text-xs font-medium px-3.5 py-2 rounded-full shadow-xl whitespace-nowrap max-w-[90vw] truncate">
        Đã nhặt vật phẩm
      </div>
    </main>

    <!-- BOTTOM MOBILE ACTION DOCK -->
    <nav id="bottom-dock" class="relative z-20 grid grid-cols-5 gap-1 p-1.5 bg-slate-950 border-t border-slate-800/90 shrink-0">
      <button data-tab="map" type="button" class="dock-btn flex flex-col items-center justify-center py-1.5 rounded-lg bg-slate-900/90 border border-slate-800 text-slate-300 hover:border-teal-500/60 active:scale-95 transition">
        <span class="text-base leading-none">🗺️</span>
        <span class="text-[10px] mt-1 font-medium">Bản đồ</span>
      </button>
      <button data-tab="radio" type="button" class="dock-btn flex flex-col items-center justify-center py-1.5 rounded-lg bg-slate-900/90 border border-slate-800 text-slate-300 hover:border-teal-500/60 active:scale-95 transition relative">
        <span class="text-base leading-none">📻</span>
        <span class="text-[10px] mt-1 font-medium">Radio</span>
        <span id="radio-dot" class="hidden absolute top-1 right-2 w-2 h-2 rounded-full bg-amber-400 animate-pulse"></span>
      </button>
      <button data-tab="inventory" type="button" class="dock-btn flex flex-col items-center justify-center py-1.5 rounded-lg bg-slate-900/90 border border-slate-800 text-slate-300 hover:border-teal-500/60 active:scale-95 transition">
        <span class="text-base leading-none">🎒</span>
        <span class="text-[10px] mt-1 font-medium">Túi đồ</span>
      </button>
      <button data-tab="docs" type="button" class="dock-btn flex flex-col items-center justify-center py-1.5 rounded-lg bg-slate-900/90 border border-slate-800 text-slate-300 hover:border-teal-500/60 active:scale-95 transition">
        <span class="text-base leading-none">📄</span>
        <span class="text-[10px] mt-1 font-medium">Hồ sơ</span>
      </button>
      <button id="btn-stealth-toggle" type="button" class="flex flex-col items-center justify-center py-1.5 rounded-lg bg-slate-900/90 border border-slate-800 text-slate-300 hover:border-teal-500/60 active:scale-95 transition">
        <span id="stealth-icon" class="text-base leading-none">🔦</span>
        <span id="stealth-label" class="text-[10px] mt-1 font-medium">Đèn / Ẩn</span>
      </button>
    </nav>

    <!-- SLIDE-UP MODAL / DRAWER -->
    <div id="modal-overlay" class="hidden absolute inset-0 z-30 bg-black/75 backdrop-blur-sm flex items-end sm:items-center justify-center p-2">
      <div id="modal-card" class="w-full max-h-[86%] bg-slate-950 border border-slate-700/90 rounded-2xl flex flex-col overflow-hidden shadow-2xl">
        <div class="flex items-center justify-between px-4 py-3 border-b border-slate-800 bg-slate-900/80 shrink-0">
          <h2 id="modal-title" class="font-mono-tech text-sm font-bold text-teal-300 tracking-wide uppercase">Tiêu đề</h2>
          <button id="modal-close" type="button" class="w-7 h-7 rounded-lg bg-slate-800 text-slate-300 hover:text-white flex items-center justify-center text-sm">✕</button>
        </div>
        <div id="modal-body" class="p-4 overflow-y-auto custom-scroll flex-1 space-y-3 text-sm">
          <!-- Dynamic modal content -->
        </div>
      </div>
    </div>

    <!-- TITLE / INTRO OVERLAY -->
    <div id="title-screen" class="absolute inset-0 z-40 bg-slate-950 flex flex-col items-center justify-between p-6 text-center">
      <div class="w-full flex items-center justify-between text-[10px] font-mono-tech text-slate-500">
        <span>BLACKMOOR ISLAND • 61°N</span>
        <span>DEC 2026 • BUILD 1.0</span>
      </div>

      <div class="my-auto space-y-4 max-w-sm">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-teal-950/60 border border-teal-800/60 text-teal-300 font-mono-tech text-[11px]">
          <span class="w-2 h-2 rounded-full bg-teal-400 animate-pulse"></span>
          SIGNAL DETECTED • 104.2 MHz
        </div>
        <h1 class="text-3xl sm:text-4xl font-bold tracking-widest text-white leading-tight">
          THE LAST<br/><span class="text-teal-400">FREQUENCY</span>
        </h1>
        <p class="text-xs sm:text-sm text-slate-400 leading-relaxed">
          Mười năm sau khi em gái Alice mất tích, một tín hiệu cầu cứu vang lên từ hòn đảo nghiên cứu bỏ hoang giữa Bắc Đại Tây Dương.
        </p>
        <div class="pt-3 flex flex-col gap-2.5">
          <button id="btn-start-new" type="button" class="w-full py-3.5 rounded-xl bg-teal-500 hover:bg-teal-400 text-slate-950 font-bold tracking-wide text-sm shadow-lg shadow-teal-500/20 active:scale-[0.98] transition">
            BẮT ĐẦU HÀNH TRÌNH (CH01)
          </button>
          <button id="btn-continue" type="button" class="hidden w-full py-3 rounded-xl bg-slate-900 hover:bg-slate-800 text-teal-300 border border-teal-700/60 font-semibold text-sm active:scale-[0.98] transition">
            TIẾP TỤC BẢN LƯU
          </button>
        </div>
        <p class="text-[11px] text-slate-500 pt-2">
          🎧 Khuyên dùng tai nghe • Di chuyển ngón tay trên màn hình để soi đèn pin
        </p>
      </div>

      <div class="text-[10px] font-mono-tech text-slate-600">
        PROJECT ECHO // ETHAN COLE • PSYCHOLOGICAL HORROR
      </div>
    </div>

    <!-- BLACK INTRO CUTSCENE OVERLAY -->
    <div id="cutscene-screen" class="hidden absolute inset-0 z-[45] bg-black flex flex-col items-center justify-center p-6 text-center">
      <div id="cutscene-tag" class="font-mono-tech text-[11px] text-teal-400/80 tracking-widest uppercase mb-4">RADIO STATIC • 104.2 MHz</div>
      <p id="cutscene-text" class="text-lg sm:text-xl font-medium text-slate-100 leading-relaxed max-w-sm min-h-[4rem]"></p>
      <button id="btn-cutscene-next" type="button" class="mt-8 px-6 py-2.5 rounded-xl bg-slate-900 border border-teal-600/60 text-teal-300 font-mono-tech text-xs hover:bg-slate-800 active:scale-95 transition">
        TIẾP TỤC ▸
      </button>
    </div>
  </div>

  <script>
    (function () {
      'use strict';

      // ============================================================
      // 1. WEB AUDIO API PROCEDURAL HORROR SOUND ENGINE
      // ============================================================
      const AudioEngine = {
        ctx: null,
        muted: false,
        droneOsc: null,
        droneGain: null,
        staticNode: null,
        staticGain: null,

        init() {
          if (this.ctx) {
            if (this.ctx.state === 'suspended') this.ctx.resume();
            return;
          }
          const AudioCtx = window.AudioContext || window.webkitAudioContext;
          if (!AudioCtx) return;
          this.ctx = new AudioCtx();
          this.startAmbience();
        },

        startAmbience() {
          if (!this.ctx || this.droneOsc) return;
          try {
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            const filter = this.ctx.createBiquadFilter();
            osc.type = 'sawtooth';
            osc.frequency.value = 42;
            filter.type = 'lowpass';
            filter.frequency.value = 110;
            gain.gain.value = this.muted ? 0 : 0.045;
            osc.connect(filter);
            filter.connect(gain);
            gain.connect(this.ctx.destination);
            osc.start();
            this.droneOsc = osc;
            this.droneGain = gain;
          } catch (e) {}
        },

        setMuted(m) {
          this.muted = m;
          if (this.droneGain && this.ctx) {
            this.droneGain.gain.setTargetAtTime(m ? 0 : 0.045, this.ctx.currentTime, 0.1);
          }
          if (this.staticGain && this.ctx) {
            this.staticGain.gain.setTargetAtTime(0, this.ctx.currentTime, 0.05);
          }
        },

        playBeep(freq = 660, duration = 0.08, type = 'sine', vol = 0.08) {
          if (this.muted || !this.ctx) return;
          try {
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = type;
            osc.frequency.setValueAtTime(freq, this.ctx.currentTime);
            gain.gain.setValueAtTime(vol, this.ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + duration);
            osc.connect(gain);
            gain.connect(this.ctx.destination);
            osc.start();
            osc.stop(this.ctx.currentTime + duration);
          } catch (e) {}
        },

        playStaticBurst(duration = 0.35, vol = 0.08) {
          if (this.muted || !this.ctx) return;
          try {
            const bufSize = Math.floor(this.ctx.sampleRate * duration);
            const buffer = this.ctx.createBuffer(1, bufSize, this.ctx.sampleRate);
            const data = buffer.getChannelData(0);
            for (let i = 0; i < bufSize; i++) data[i] = (Math.random() * 2 - 1) * 0.6;
            const src = this.ctx.createBufferSource();
            src.buffer = buffer;
            const filter = this.ctx.createBiquadFilter();
            filter.type = 'bandpass';
            filter.frequency.value = 1400;
            const gain = this.ctx.createGain();
            gain.gain.setValueAtTime(vol, this.ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + duration);
            src.connect(filter);
            filter.connect(gain);
            gain.connect(this.ctx.destination);
            src.start();
          } catch (e) {}
        },

        playHeartbeat() {
          if (this.muted || !this.ctx) return;
          this.playBeep(58, 0.14, 'sine', 0.22);
          setTimeout(() => this.playBeep(48, 0.18, 'sine', 0.16), 190);
        },

        playHorrorSting() {
          if (this.muted || !this.ctx) return;
          this.playBeep(110, 0.9, 'sawtooth', 0.09);
          this.playBeep(116.5, 0.9, 'sawtooth', 0.08);
          this.playStaticBurst(0.45, 0.11);
        },

        playShutter() {
          this.playStaticBurst(0.06, 0.12);
          this.playBeep(1200, 0.04, 'square', 0.05);
        },

        playKnock() {
          if (this.muted || !this.ctx) return;
          [0, 260, 520].forEach(delay => {
            setTimeout(() => this.playBeep(95, 0.09, 'triangle', 0.22), delay);
          });
        }
      };

      // ============================================================
      // 2. GAME DATA (FAITHFUL TO GDD SECTIONS II - VII)
      // ============================================================
      const ITEMS_DB = {
        ITEM_001: { id: 'ITEM_001', name: 'Old Camera', icon: '📷', desc: 'Chiếc máy ảnh kỹ thuật số cũ còn lưu 5 bức ảnh kỳ lạ.', usable: true, actionLabel: 'Xem 5 bức ảnh' },
        ITEM_002: { id: 'ITEM_002', name: 'Fuse A', icon: '⚡', desc: 'Cầu chì cao áp loại A dùng cho máy phát hải đăng.' },
        ITEM_003: { id: 'ITEM_003', name: 'Fuse B', icon: '⚡', desc: 'Cầu chì cao áp loại B tìm thấy trong làng.' },
        ITEM_004: { id: 'ITEM_004', name: 'Fuse C', icon: '⚡', desc: 'Cầu chì cao áp loại C nằm gần chân hải đăng.' },
        ITEM_005: { id: 'ITEM_005', name: 'Lighthouse Key', icon: '🗝️', desc: 'Chìa khóa đồng gỉ sét mở cửa tháp hải đăng Blackmoor.' },
        ITEM_006: { id: 'ITEM_006', name: 'Research ID Card', icon: '🪪', desc: 'Thẻ nhân viên từ tính mở cổng Trạm Nghiên Cứu.' },
        ITEM_007: { id: 'ITEM_007', name: 'Audio Recorder', icon: '🎙️', desc: 'Máy ghi âm chứa các bản thu bí mật của Dr. Victor Hale.', usable: true, actionLabel: 'Nghe băng ghi âm' },
        ITEM_008: { id: 'ITEM_008', name: 'Medical Report', icon: '📋', desc: 'Hồ sơ y tế về sự cố thần kinh năm 2016 liên quan đến Alice & Ethan.', usable: true, actionLabel: 'Đọc hồ sơ 2016' },
        ITEM_009: { id: 'ITEM_009', name: 'Server Access Card', icon: '💳', desc: 'Thẻ truy cập cấp cao mở phòng Lưu Trữ Dữ Liệu ngầm.' },
        ITEM_010: { id: 'ITEM_010', name: "Dr. Hale's Diary", icon: '📓', desc: 'Nhật ký cuối cùng của Giám đốc dự án PROJECT ECHO.', usable: true, actionLabel: 'Đọc nhật ký cuối' },
        ITEM_011: { id: 'ITEM_011', name: 'Memory Fragment', icon: '💎', desc: 'Mảnh dữ liệu sóng điện từ chứa ký ức gốc chưa bị biến dạng.' },
        ITEM_012: { id: 'ITEM_012', name: "Alice's Photograph", icon: '🖼️', desc: 'Bức ảnh Alice cười trên bến tàu Blackmoor, mặt sau ghi "2016".' }
      };

      const CORE_DOCS = {
        DOC_001: {
          id: 'DOC_001',
          title: 'Project Echo Introduction',
          text: '“PROJECT ECHO was established in 1978 to investigate the possibility of preserving human memories through electromagnetic signals.”'
        },
        DOC_002: {
          id: 'DOC_002',
          title: 'Neural Signal Research',
          text: '“Subject memories may be reconstructed through recorded neural patterns. However, the reconstructed personality cannot be verified as the original consciousness.”'
        },
        DOC_003: {
          id: 'DOC_003',
          title: 'Missing Researchers',
          text: '“Several researchers have reported hearing voices of deceased family members through the communication system.”'
        },
        DOC_004: {
          id: 'DOC_004',
          title: 'Final Experiment',
          text: '“Do not activate the central transmitter under any circumstances.”'
        }
      };

      const SECRET_DOCS_DB = [
        { id: 'SEC_01', map: 'MAP_01', title: 'Sổ nhật ký bến tàu #1', text: 'Tàu tiếp tế cuối cùng rời Blackmoor ngày 14/12/2016 và không bao giờ quay lại.' },
        { id: 'SEC_02', map: 'MAP_01', title: 'Mảnh giấy trong khoang thuyền', text: '“Nếu bạn tỉnh dậy trên thuyền với chiếc radio này, đừng tin vào ký ức của mình.”' },
        { id: 'SEC_03', map: 'MAP_02', title: 'Thư bỏ dở trong ngôi làng', text: 'Cư dân làng cá đã nghe thấy tiếng người thân đã khuất gọi từ phía hải đăng suốt 3 tuần.' },
        { id: 'SEC_04', map: 'MAP_02', title: 'Nhật ký gương vỡ', text: '“Hắn mặc đồ nghiên cứu cũ, cao khoảng 1m85, và nhìn tôi bằng chính khuôn mặt của tôi.”' },
        { id: 'SEC_05', map: 'MAP_03', title: 'Biên bản tần số 104.2 MHz', text: 'Sóng mang 104.2 MHz không phát đi ngoài biển — nó phản xạ ngược vào não bộ người trên đảo.' },
        { id: 'SEC_06', map: 'MAP_03', title: 'Báo cáo tàu ma Blackmoor', text: 'Không có con tàu nào ngoài khơi. Đèn hải đăng chỉ kích hoạt ảo giác thị giác của vòng lặp.' },
        { id: 'SEC_07', map: 'MAP_04', title: 'Bản ghi xóa dữ liệu Ethan', text: 'Lệnh quản trị viên Dr. Hale: Xóa toàn bộ hồ sơ nhân sự Ethan Cole khỏi máy chủ công khai.' },
        { id: 'SEC_08', map: 'MAP_04', title: 'Ghi chú mật khẩu Alice', text: 'Alice đặt mật khẩu máy tính là ALICE2016 để cảnh báo Ethan nếu anh quay lại.' },
        { id: 'SEC_09', map: 'MAP_05', title: 'Nhật ký bản sao #044', text: '“Tôi đã đến phòng điều khiển. Tôi đã phá hủy máy phát. Tại sao tôi vẫn đang ở trên thuyền?”' },
        { id: 'SEC_10', map: 'MAP_05', title: 'Báo cáo The Operator', text: 'Bản sao cũ không bị tiêu hủy hoàn toàn sẽ tồn tại như thực thể nhiễu sóng: THE OPERATOR.' },
        { id: 'SEC_11', map: 'MAP_05', title: 'Sơ đồ lõi ký ức (Memory Core)', text: 'Chỉ khi thu thập đủ 12 hồ sơ bí mật, tần số gốc mới có thể mở khóa lớp lõi thật sự.' },
        { id: 'SEC_12', map: 'MAP_06', title: 'Lời nhắn cuối của Dr. Hale', text: '“Nếu có một Ethan nhận ra bản thân và mang theo đủ mảnh sự thật, hãy bước vào Lõi Ký Ức.”' }
      ];

      const CAMERA_PHOTOS = [
        { id: 'Photo_01', label: 'PHOTO_01 — 12 nhà nghiên cứu', count: 12, note: 'Đội nghiên cứu Project Echo đứng trước trạm. Alice đứng ở hàng đầu.' },
        { id: 'Photo_02', label: 'PHOTO_02 — 11 nhà nghiên cứu', count: 11, note: 'Một người ở góc trái đã biến mất khỏi bức ảnh.' },
        { id: 'Photo_03', label: 'PHOTO_03 — 10 nhà nghiên cứu', count: 10, note: 'Bóng mờ xuất hiện phía sau cửa kính trạm nghiên cứu.' },
        { id: 'Photo_04', label: 'PHOTO_04 — 5 nhà nghiên cứu', count: 5, note: 'Hơn một nửa đội ngũ đã biến mất. Không ai còn mỉm cười.' },
        { id: 'Photo_05', label: 'PHOTO_05 — Ethan đứng một mình', count: 1, note: 'Chỉ còn Ethan đứng giữa màn sương. Tại sao mình lại có mặt trong bức ảnh năm 2016?' }
      ];

      const AUDIO_LOGS = [
        { id: 'LOG_01', title: 'Băng #01 — Khởi động Project Echo', text: '“Ngày 03/11/2016. Tín hiệu não của Alice cực kỳ ổn định. Nhưng Ethan lại có phản ứng cộng hưởng bất thường với tần số 104.2 MHz.”' },
        { id: 'LOG_02', title: 'Băng #02 — Sự cố phòng thí nghiệm', text: '“Ngày 12/12/2016. Máy phát trung tâm quá tải. Alice đã cố ngắt cầu dao... nhưng ý thức của cả hai đã bị hút vào bộ nhớ sóng.”' },
        { id: 'LOG_03', title: 'Băng #03 — Bản sao ETHAN_127', text: '“Chúng tôi đã thử tái tạo Ethan 126 lần. Mỗi lần thất bại, bản sao cũ lại lang thang trong trạm. Nếu cậu đang nghe băng này... cậu là ETHAN_127.”' }
      ];

      const QUESTS_INFO = {
        Q001: { ch: 1, title: 'The Last Message', desc: 'Tìm đèn pin, máy thu vô tuyến và tiến vào bến tàu.' },
        Q002: { ch: 1, title: 'The Photograph', desc: 'Tìm chiếc máy ảnh cũ và xem đủ 5 bức ảnh.' },
        Q003: { ch: 1, title: 'The Empty House', desc: 'Khám phá căn nhà trống trong làng và tìm chìa khóa hải đăng.' },
        Q004: { ch: 2, title: 'The Lighthouse', desc: 'Tìm 3 cầu chì (A, B, C), khôi phục điện hải đăng và dò radio 104.2 MHz.' },
        Q005: { ch: 2, title: 'Project Echo', desc: 'Vào Trạm nghiên cứu và thu thập đủ 4 tài liệu Project Echo.' },
        Q006: { ch: 2, title: 'The Operator', desc: 'Kiểm tra phòng Camera giám sát và sống sót trước The Operator.' },
        Q007: { ch: 3, title: 'The Forgotten Room', desc: 'Mở khóa máy tính trong phòng bị lãng quên (mật khẩu: ALICE2016).' },
        Q008: { ch: 3, title: 'The First Experiment', desc: 'Đọc hồ sơ 2016, vượt qua hành lang biến đổi & thoát The Operator.' },
        Q009: { ch: 4, title: 'The Underground', desc: 'Xuống Cơ sở ngầm và nghe đủ 3 bản ghi âm của Dr. Hale.' },
        Q010: { ch: 4, title: 'The Other Ethan', desc: 'Vào Phòng lưu trữ dữ liệu và đối mặt với sự thật về ETHAN_127.' },
        Q011: { ch: 5, title: 'The Truth', desc: 'Tìm và đọc nhật ký cuối cùng của Dr. Hale về sự cố 2016.' },
        Q012: { ch: 5, title: 'The Final Choice', desc: 'Tiến vào Phòng điều khiển và đưa ra lựa chọn cuối cùng.' }
      };

      const MAPS = {
        MAP_01: { id: 'MAP_01', name: 'Bến tàu', sub: 'Điểm bắt đầu • Blackmoor Dock', chapter: 1 },
        MAP_02: { id: 'MAP_02', name: 'Ngôi làng', sub: 'Làng bỏ hoang & Căn nhà trống', chapter: 1 },
        MAP_03: { id: 'MAP_03', name: 'Hải đăng', sub: 'Tháp hải đăng & Trạm phát sóng', chapter: 2 },
        MAP_04: { id: 'MAP_04', name: 'Trạm nghiên cứu', sub: 'Phòng hồ sơ, CCTV & Phòng bị lãng quên', chapter: 2 },
        MAP_05: { id: 'MAP_05', name: 'Cơ sở ngầm', sub: 'Lab A, Medical, Memory Storage & Server', chapter: 4 },
        MAP_06: { id: 'MAP_06', name: 'Phòng điều khiển', sub: 'Central Transmitter & Memory Core', chapter: 5 }
      };

      const RADIO_CHANNELS = [
        { freq: 91.7, tol: 0.4, speaker: 'DR. VICTOR HALE (NHIỄU SÓNG)', text: '“...đừng tin vào những bức ảnh... tần số này không cứu được ai đâu...”' },
        { freq: 104.2, tol: 0.3, speaker: 'ALICE (104.2 MHz)', text: '“Ethan! Anh đến rồi sao? Đến Trạm Nghiên Cứu... em vẫn đang đợi anh ở lõi phát sóng...”' },
        { freq: 107.8, tol: 0.4, speaker: 'ETHAN_126 (TÍN HIỆU LẶP)', text: '“...tắt đèn pin đi... hắn đang ở ngay sau lưng cậu... đừng kích hoạt máy phát...”' }
      ];

      // ============================================================
      // 3. GAME STATE (MATCHES GDD SECTION VII VARIABLES)
      // ============================================================
      const SAVE_KEY = 'the_last_frequency_mobile_save_v1';

      function createInitialState() {
        return {
          CurrentChapter: 1,
          CurrentQuest: 'Q001',
          CurrentMap: 'MAP_01',
          HasFlashlight: false,
          HasRadio: false,
          FlashlightOn: false,
          IsHiding: false,
          RadioFreq: 96.5,
          Inventory: [],
          CoreDocs: [],
          SecretDocs: [],
          PhotosViewed: [],
          AudioLogsHeard: [],
          Flags: {
            introDone: false,
            villageUnlocked: false,
            lighthouseUnlocked: false,
            lighthousePowered: false,
            radio1042Tuned: false,
            researchUnlocked: false,
            cctvSurvived: false,
            pcUnlocked: false,
            medicalRead: false,
            corridorSurvived: false,
            undergroundUnlocked: false,
            ethan127Confronted: false,
            diaryRead: false,
            controlRoomUnlocked: false,
            endingReached: null
          }
        };
      }

      let state = createInitialState();

      function saveGame(silent = true) {
        try {
          localStorage.setItem(SAVE_KEY, JSON.stringify(state));
          if (!silent) showToast('💾 Đã lưu tiến trình game');
        } catch (e) {}
      }

      function loadGame() {
        try {
          const raw = localStorage.getItem(SAVE_KEY);
          if (!raw) return false;
          const parsed = JSON.parse(raw);
          state = Object.assign(createInitialState(), parsed);
          state.Flags = Object.assign(createInitialState().Flags, parsed.Flags || {});
          return true;
        } catch (e) {
          return false;
        }
      }

      // ============================================================
      // 4. DOM REFERENCES & HELPERS
      // ============================================================
      const el = {
        shell: document.getElementById('app-shell'),
        hudChapter: document.getElementById('hud-chapter'),
        hudLocation: document.getElementById('hud-location'),
        hudQuest: document.getElementById('hud-quest'),
        hudThreat: document.getElementById('hud-threat-badge'),
        hudBpm: document.getElementById('hud-bpm'),
        btnMute: document.getElementById('btn-mute'),
        btnMenu: document.getElementById('btn-menu'),
        canvas: document.getElementById('scene-canvas'),
        dangerOverlay: document.getElementById('danger-overlay'),
        pillFlash: document.getElementById('pill-flashlight'),
        pillSecrets: document.getElementById('pill-secrets'),
        pillStealth: document.getElementById('pill-stealth'),
        stealthPanel: document.getElementById('stealth-panel'),
        stealthTimer: document.getElementById('stealth-timer'),
        stealthDetectBar: document.getElementById('stealth-detect-bar'),
        stealthHint: document.getElementById('stealth-hint'),
        hotspots: document.getElementById('hotspots-container'),
        dlgSpeaker: document.getElementById('dialogue-speaker'),
        dlgHint: document.getElementById('dialogue-hint'),
        dlgText: document.getElementById('dialogue-text'),
        toast: document.getElementById('toast-box'),
        radioDot: document.getElementById('radio-dot'),
        btnStealthToggle: document.getElementById('btn-stealth-toggle'),
        stealthIcon: document.getElementById('stealth-icon'),
        stealthLabel: document.getElementById('stealth-label'),
        modalOverlay: document.getElementById('modal-overlay'),
        modalTitle: document.getElementById('modal-title'),
        modalBody: document.getElementById('modal-body'),
        modalClose: document.getElementById('modal-close'),
        titleScreen: document.getElementById('title-screen'),
        btnStartNew: document.getElementById('btn-start-new'),
        btnContinue: document.getElementById('btn-continue'),
        cutsceneScreen: document.getElementById('cutscene-screen'),
        cutsceneTag: document.getElementById('cutscene-tag'),
        cutsceneText: document.getElementById('cutscene-text'),
        btnCutsceneNext: document.getElementById('btn-cutscene-next')
      };

      let toastTimer = null;
      function showToast(msg) {
        el.toast.textContent = msg;
        el.toast.classList.remove('opacity-0');
        el.toast.classList.add('opacity-100');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(() => {
          el.toast.classList.remove('opacity-100');
          el.toast.classList.add('opacity-0');
        }, 2400);
      }

      function setDialogue(speaker, text, hint = 'Chạm cảnh để soi đèn pin') {
        el.dlgSpeaker.textContent = speaker;
        el.dlgText.textContent = text;
        el.dlgHint.textContent = hint;
      }

      function triggerGlitch(ms = 420) {
        el.shell.classList.add('glitch-active');
        AudioEngine.playStaticBurst(0.25, 0.09);
        setTimeout(() => el.shell.classList.remove('glitch-active'), ms);
      }

      function hasItem(id) {
        return state.Inventory.includes(id);
      }

      function addItem(id) {
        if (!hasItem(id)) {
          state.Inventory.push(id);
          const item = ITEMS_DB[id];
          AudioEngine.playBeep(740, 0.1, 'sine', 0.08);
          showToast(`${item.icon} Đã nhặt: ${item.name}`);
          saveGame();
        }
      }

      function addCoreDoc(id) {
        if (!state.CoreDocs.includes(id)) {
          state.CoreDocs.push(id);
          AudioEngine.playBeep(620, 0.12, 'triangle', 0.08);
          showToast(`📄 Tài liệu Project Echo (${state.CoreDocs.length}/4)`);
          saveGame();
        }
      }

      function addSecretDoc(id) {
        if (!state.SecretDocs.includes(id)) {
          state.SecretDocs.push(id);
          AudioEngine.playBeep(880, 0.14, 'sine', 0.08);
          showToast(`📂 Đã thu thập hồ sơ bí mật (${state.SecretDocs.length}/12)`);
          saveGame();
        }
      }

      function advanceQuest(questId) {
        const q = QUESTS_INFO[questId];
        if (!q) return;
        state.CurrentQuest = questId;
        state.CurrentChapter = q.ch;
        showToast(`🎯 Nhiệm vụ mới: ${questId} — ${q.title}`);
        saveGame();
        updateUI();
      }

      // ============================================================
      // 5. STEALTH ENCOUNTER SYSTEM (THE OPERATOR)
      // ============================================================
      const Stealth = {
        active: false,
        timeLeft: 10.0,
        detection: 10,
        interval: null,
        hbInterval: null,
        onSuccess: null,

        start(durationSec, onSuccessCallback) {
          if (this.active) return;
          this.active = true;
          this.timeLeft = durationSec;
          this.detection = 15;
          this.onSuccess = onSuccessCallback;

          el.stealthPanel.classList.remove('hidden');
          el.dangerOverlay.classList.remove('hidden');
          el.hudThreat.classList.remove('hidden');
          el.hudThreat.classList.add('flex');
          AudioEngine.playHorrorSting();
          triggerGlitch(600);
          setDialogue('THE OPERATOR', 'Tiếng bước chân nặng nề và nhiễu sóng đang tiến sát... Tắt đèn pin và ẨN NẤP ngay!', 'Nhấn nút Đèn / Ẩn ở góc phải dưới');

          this.hbInterval = setInterval(() => {
            if (!this.active) return;
            AudioEngine.playHeartbeat();
            el.hudBpm.textContent = `${110 + Math.floor(this.detection * 0.6)} BPM`;
          }, 780);

          this.interval = setInterval(() => {
            if (!this.active) return;
            this.timeLeft = Math.max(0, this.timeLeft - 0.1);
            el.stealthTimer.textContent = `${this.timeLeft.toFixed(1)}s`;

            if (state.IsHiding && !state.FlashlightOn) {
              this.detection = Math.max(0, this.detection - 1.8);
              el.stealthHint.innerHTML = '<span class="text-emerald-300">✓ Tốt! Giữ yên lặng cho đến khi hắn bỏ đi...</span>';
            } else {
              const rate = state.FlashlightOn ? 4.2 : 2.6;
              this.detection = Math.min(100, this.detection + rate);
              el.stealthHint.innerHTML = '⚠ <b class="text-amber-300">Tắt đèn pin & nhấn Ẩn nấp ngay!</b> Hắn đang nhìn thấy bạn!';
            }

            el.stealthDetectBar.style.width = `${this.detection}%`;

            if (this.detection >= 100) {
              this.fail();
            } else if (this.timeLeft <= 0) {
              this.succeed();
            }
          }, 100);

          updateUI();
        },

        stop() {
          this.active = false;
          clearInterval(this.interval);
          clearInterval(this.hbInterval);
          el.stealthPanel.classList.add('hidden');
          el.dangerOverlay.classList.add('hidden');
          el.hudThreat.classList.add('hidden');
          el.hudThreat.classList.remove('flex');
          state.IsHiding = false;
        },

        succeed() {
          const cb = this.onSuccess;
          this.stop();
          AudioEngine.playBeep(520, 0.2, 'sine', 0.08);
          showToast('✓ Bạn đã thoát khỏi The Operator!');
          if (cb) cb();
          updateUI();
        },

        fail() {
          this.stop();
          AudioEngine.playHorrorSting();
          triggerGlitch(900);
          openModal('BỊ PHÁT HIỆN', `
            <div class="text-center space-y-3 py-2">
              <div class="text-4xl">👁️</div>
              <p class="text-red-400 font-mono-tech font-bold">THE OPERATOR ĐÃ TÌM THẤY BẠN</p>
              <p class="text-slate-300 text-xs leading-relaxed">
                Ánh đèn pin đã thu hút thực thể nhiễu sóng. Khi thanh cảnh báo xuất hiện, hãy tắt đèn pin và giữ trạng thái <b>Ẩn nấp</b> cho đến hết giờ.
              </p>
              <button id="btn-retry-stealth" class="w-full py-2.5 rounded-xl bg-red-600 hover:bg-red-500 text-white font-bold text-xs">
                THỬ LẠI TỪ ĐIỂM LƯU
              </button>
            </div>
          `);
          document.getElementById('btn-retry-stealth').onclick = () => {
            closeModal();
            updateUI();
          };
        }
      };

      // ============================================================
      // 6. FIRST-PERSON ATMOSPHERIC CANVAS RENDERER
      // ============================================================
      const ctx = el.canvas.getContext('2d');
      let pointer = { x: 0.5, y: 0.45 };
      let particles = Array.from({ length: 32 }, () => ({
        x: Math.random(),
        y: Math.random(),
        r: Math.random() * 1.8 + 0.6,
        vx: (Math.random() - 0.5) * 0.0006,
        vy: Math.random() * 0.0008 + 0.0002,
        a: Math.random() * 0.35 + 0.1
      }));

      function resizeCanvas() {
        const rect = el.canvas.parentElement.getBoundingClientRect();
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        el.canvas.width = Math.floor(rect.width * dpr);
        el.canvas.height = Math.floor(rect.height * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }

      function updatePointer(clientX, clientY) {
        const rect = el.canvas.getBoundingClientRect();
        pointer.x = Math.max(0, Math.min(1, (clientX - rect.left) / rect.width));
        pointer.y = Math.max(0, Math.min(1, (clientY - rect.top) / rect.height));
      }

      el.canvas.addEventListener('pointerdown', (e) => {
        AudioEngine.init();
        updatePointer(e.clientX, e.clientY);
      });
      el.canvas.addEventListener('pointermove', (e) => {
        if (e.buttons > 0 || e.pointerType === 'mouse') {
          updatePointer(e.clientX, e.clientY);
        }
      });

      function drawScene(t) {
        const w = el.canvas.clientWidth;
        const h = el.canvas.clientHeight;
        if (!w || !h) return;

        // Base sky/wall gradient by map
        const mapPalettes = {
          MAP_01: ['#06101c', '#0d1e2e', '#04080f'],
          MAP_02: ['#090d14', '#161b24', '#05070a'],
          MAP_03: ['#050e17', '#102130', '#040910'],
          MAP_04: ['#080f12', '#121f24', '#050a0c'],
          MAP_05: ['#0a0912', '#181426', '#050408'],
          MAP_06: ['#071216', '#0e292b', '#03080a']
        };
        const pal = mapPalettes[state.CurrentMap] || mapPalettes.MAP_01;
        const bgGrad = ctx.createLinearGradient(0, 0, 0, h);
        bgGrad.addColorStop(0, pal[0]);
        bgGrad.addColorStop(0.58, pal[1]);
        bgGrad.addColorStop(1, pal[2]);
        ctx.fillStyle = bgGrad;
        ctx.fillRect(0, 0, w, h);

        // Draw map-specific silhouettes
        ctx.save();
        if (state.CurrentMap === 'MAP_01') {
          // Foggy sea & wooden dock posts
          ctx.fillStyle = '#07131e';
          ctx.fillRect(0, h * 0.56, w, h * 0.44);
          // Pier planks
          ctx.fillStyle = '#151c24';
          ctx.beginPath();
          ctx.moveTo(w * 0.25, h);
          ctx.lineTo(w * 0.42, h * 0.58);
          ctx.lineTo(w * 0.58, h * 0.58);
          ctx.lineTo(w * 0.75, h);
          ctx.closePath();
          ctx.fill();
          // Posts
          ctx.fillStyle = '#0c1117';
          [0.32, 0.68].forEach(px => ctx.fillRect(w * px - 6, h * 0.52, 12, h * 0.24));
          // Distant lighthouse silhouette
          ctx.fillStyle = '#0c1622';
          ctx.fillRect(w * 0.78, h * 0.34, 14, h * 0.22);
        } else if (state.CurrentMap === 'MAP_02') {
          // Abandoned village houses
          ctx.fillStyle = '#0c1018';
          ctx.fillRect(w * 0.1, h * 0.38, w * 0.28, h * 0.34);
          ctx.beginPath();
          ctx.moveTo(w * 0.08, h * 0.38);
          ctx.lineTo(w * 0.24, h * 0.24);
          ctx.lineTo(w * 0.4, h * 0.38);
          ctx.fill();
          ctx.fillRect(w * 0.58, h * 0.34, w * 0.32, h * 0.38);
          // Faint eerie window glow
          ctx.fillStyle = 'rgba(245, 158, 11, 0.16)';
          ctx.fillRect(w * 0.68, h * 0.44, 18, 26);
        } else if (state.CurrentMap === 'MAP_03') {
          // Lighthouse tower
          ctx.fillStyle = '#111d29';
          ctx.beginPath();
          ctx.moveTo(w * 0.41, h * 0.72);
          ctx.lineTo(w * 0.45, h * 0.18);
          ctx.lineTo(w * 0.55, h * 0.18);
          ctx.lineTo(w * 0.59, h * 0.72);
          ctx.closePath();
          ctx.fill();
          if (state.Flags.lighthousePowered) {
            const angle = Math.sin(t * 0.0012) * 0.6;
            ctx.save();
            ctx.translate(w * 0.5, h * 0.2);
            ctx.rotate(angle);
            const beam = ctx.createLinearGradient(0, 0, w * 0.6, 0);
            beam.addColorStop(0, 'rgba(45, 212, 191, 0.45)');
            beam.addColorStop(1, 'rgba(45, 212, 191, 0)');
            ctx.fillStyle = beam;
            ctx.beginPath();
            ctx.moveTo(0, -8);
            ctx.lineTo(w * 0.6, -70);
            ctx.lineTo(w * 0.6, 70);
            ctx.lineTo(0, 8);
            ctx.closePath();
            ctx.fill();
            ctx.restore();
          }
        } else if (state.CurrentMap === 'MAP_04') {
          // Research station corridor & CCTV monitors
          ctx.strokeStyle = 'rgba(45, 212, 191, 0.14)';
          ctx.lineWidth = 1.5;
          ctx.strokeRect(w * 0.18, h * 0.22, w * 0.64, h * 0.46);
          ctx.strokeRect(w * 0.32, h * 0.32, w * 0.36, h * 0.26);
          // Monitor glow
          ctx.fillStyle = 'rgba(45, 212, 191, 0.18)';
          ctx.fillRect(w * 0.22, h * 0.36, 36, 24);
          ctx.fillRect(w * 0.7, h * 0.36, 36, 24);
        } else if (state.CurrentMap === 'MAP_05') {
          // Underground server racks
          for (let i = 0; i < 4; i++) {
            const rx = w * (0.12 + i * 0.21);
            ctx.fillStyle = '#0e0c18';
            ctx.fillRect(rx, h * 0.2, w * 0.14, h * 0.54);
            for (let j = 0; j < 6; j++) {
              const blink = Math.sin(t * 0.005 + i * 2 + j) > 0.2;
              ctx.fillStyle = blink ? '#2dd4bf' : '#ef4444';
              ctx.fillRect(rx + 8, h * 0.24 + j * 22, 4, 4);
            }
          }
        } else if (state.CurrentMap === 'MAP_06') {
          // Central Transmitter & Memory Core
          const pulse = 0.5 + 0.5 * Math.sin(t * 0.003);
          const cx = w * 0.5, cy = h * 0.42;
          const coreGrad = ctx.createRadialGradient(cx, cy, 6, cx, cy, 90 + pulse * 25);
          coreGrad.addColorStop(0, 'rgba(45, 212, 191, 0.85)');
          coreGrad.addColorStop(0.4, 'rgba(45, 212, 191, 0.2)');
          coreGrad.addColorStop(1, 'rgba(0, 0, 0, 0)');
          ctx.fillStyle = coreGrad;
          ctx.beginPath();
          ctx.arc(cx, cy, 115, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = 'rgba(45, 212, 191, 0.55)';
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(cx, cy, 34 + pulse * 6, 0, Math.PI * 2);
          ctx.stroke();
        }
        ctx.restore();

        // Operator silhouette when hunting
        if (Stealth.active) {
          const ox = w * (0.5 + Math.sin(t * 0.002) * 0.18);
          const oy = h * 0.34;
          ctx.save();
          ctx.fillStyle = `rgba(10, 10, 15, ${0.7 + Math.random() * 0.25})`;
          ctx.beginPath();
          ctx.arc(ox, oy, 16, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillRect(ox - 20, oy + 16, 40, 95);
          // Glowing static eyes
          ctx.fillStyle = 'rgba(239, 68, 68, 0.85)';
          ctx.fillRect(ox - 7, oy - 3, 4, 3);
          ctx.fillRect(ox + 3, oy - 3, 4, 3);
          ctx.restore();
        }

        // Fog / Dust particles
        particles.forEach(p => {
          p.x = (p.x + p.vx + 1) % 1;
          p.y = (p.y + p.vy) % 1;
          ctx.fillStyle = `rgba(186, 230, 253, ${p.a})`;
          ctx.beginPath();
          ctx.arc(p.x * w, p.y * h, p.r, 0, Math.PI * 2);
          ctx.fill();
        });

        // Darkness & Flashlight Mask
        const fx = pointer.x * w;
        const fy = pointer.y * h;
        const darkGrad = ctx.createRadialGradient(
          fx, fy, state.FlashlightOn ? 18 : 10,
          fx, fy, state.FlashlightOn ? Math.max(w, h) * 0.42 : Math.max(w, h) * 0.22
        );
        if (state.IsHiding) {
          darkGrad.addColorStop(0, 'rgba(0, 0, 0, 0.72)');
          darkGrad.addColorStop(1, 'rgba(0, 0, 0, 0.96)');
        } else if (state.FlashlightOn) {
          darkGrad.addColorStop(0, 'rgba(255, 250, 235, 0.06)');
          darkGrad.addColorStop(0.55, 'rgba(5, 10, 18, 0.58)');
          darkGrad.addColorStop(1, 'rgba(2, 4, 8, 0.94)');
        } else {
          darkGrad.addColorStop(0, 'rgba(5, 10, 18, 0.55)');
          darkGrad.addColorStop(1, 'rgba(2, 4, 8, 0.92)');
        }
        ctx.fillStyle = darkGrad;
        ctx.fillRect(0, 0, w, h);

        requestAnimationFrame(drawScene);
      }

      // ============================================================
      // 7. SCENE HOTSPOTS & STORY PROGRESSION LOGIC
      // ============================================================
      function getHotspotsForCurrentMap() {
        const list = [];
        const F = state.Flags;

        if (state.CurrentMap === 'MAP_01') {
          if (!state.HasFlashlight || !state.HasRadio) {
            list.push({
              label: '🔦 Nhặt Đèn pin & Radio',
              accent: 'teal',
              onClick: () => {
                state.HasFlashlight = true;
                state.HasRadio = true;
                state.FlashlightOn = true;
                F.villageUnlocked = true;
                AudioEngine.playBeep(700, 0.12);
                setDialogue('ETHAN', 'Đèn pin và máy thu vô tuyến vẫn hoạt động. Tín hiệu 104.2 MHz phát ra từ sâu trong đảo...');
                advanceQuest('Q002');
              }
            });
          }
          if (state.HasFlashlight && !hasItem('ITEM_001')) {
            list.push({
              label: '📷 Kiểm tra Máy ảnh cũ',
              accent: 'amber',
              onClick: () => {
                addItem('ITEM_001');
                addItem('ITEM_012');
                setDialogue('ETHAN', 'Một chiếc máy ảnh cũ và ảnh của Alice năm 2016. Hãy mở Túi đồ để xem 5 bức ảnh bên trong.');
                updateUI();
              }
            });
          }
          if (state.HasFlashlight && !hasItem('ITEM_002')) {
            list.push({
              label: '⚡ Nhặt Cầu chì A (Tủ điện)',
              onClick: () => {
                addItem('ITEM_002');
                setDialogue('ETHAN', 'Cầu chì cao áp loại A. Có thể sẽ cần dùng cho tháp hải đăng.');
                updateUI();
              }
            });
          }
          if (!state.SecretDocs.includes('SEC_01')) {
            list.push({ label: '📂 Sổ nhật ký bến tàu', onClick: () => { addSecretDoc('SEC_01'); updateUI(); } });
          }
          if (!state.SecretDocs.includes('SEC_02')) {
            list.push({ label: '📂 Mảnh giấy trên thuyền', onClick: () => { addSecretDoc('SEC_02'); updateUI(); } });
          }
        }

        if (state.CurrentMap === 'MAP_02') {
          if (!hasItem('ITEM_005')) {
            list.push({
              label: '🏚️ Vào Căn nhà trống',
              accent: 'amber',
              onClick: () => {
                AudioEngine.playKnock();
                triggerGlitch(450);
                addItem('ITEM_005');
                F.lighthouseUnlocked = true;
                setDialogue('ETHAN', 'Có tiếng gõ cửa từ phía sau... nhưng không có ai cả. Trên bàn có Chìa khóa Hải đăng!');
                advanceQuest('Q004');
              }
            });
          }
          if (!hasItem('ITEM_003')) {
            list.push({
              label: '⚡ Nhặt Cầu chì B (Nhà kho)',
              onClick: () => {
                addItem('ITEM_003');
                setDialogue('ETHAN', 'Tìm thấy Cầu chì B trong hộp dụng cụ gỉ sét.');
                updateUI();
              }
            });
          }
          if (!state.SecretDocs.includes('SEC_03')) {
            list.push({ label: '📂 Thư bỏ dở trong làng', onClick: () => { addSecretDoc('SEC_03'); updateUI(); } });
          }
          if (!state.SecretDocs.includes('SEC_04')) {
            list.push({ label: '📂 Nhật ký gương vỡ', onClick: () => { addSecretDoc('SEC_04'); updateUI(); } });
          }
        }

        if (state.CurrentMap === 'MAP_03') {
          if (!hasItem('ITEM_004')) {
            list.push({
              label: '⚡ Nhặt Cầu chì C (Chân tháp)',
              onClick: () => {
                addItem('ITEM_004');
                setDialogue('ETHAN', 'Đã có Cầu chì C. Giờ mình có thể kiểm tra máy phát điện hải đăng.');
                updateUI();
              }
            });
          }
          if (!F.lighthousePowered) {
            list.push({
              label: '🔌 Lắp 3 Cầu chì (A, B, C)',
              accent: 'teal',
              onClick: () => {
                if (hasItem('ITEM_002') && hasItem('ITEM_003') && hasItem('ITEM_004')) {
                  F.lighthousePowered = true;
                  AudioEngine.playBeep(520, 0.25, 'sawtooth', 0.08);
                  el.radioDot.classList.remove('hidden');
                  setDialogue('HỆ THỐNG', 'Đèn hải đăng đã sáng! Tín hiệu Radio cực mạnh ở tần số 104.2 MHz — hãy mở Radio để dò sóng.');
                  saveGame();
                  updateUI();
                } else {
                  showToast('Cần đủ 3 cầu chì: A (Bến tàu), B (Làng), C (Hải đăng)');
                }
              }
            });
          } else if (!F.radio1042Tuned) {
            list.push({
              label: '📻 Mở Radio dò 104.2 MHz',
              accent: 'amber',
              onClick: () => openRadioModal()
            });
          }
          if (!state.SecretDocs.includes('SEC_05')) {
            list.push({ label: '📂 Biên bản 104.2 MHz', onClick: () => { addSecretDoc('SEC_05'); updateUI(); } });
          }
          if (!state.SecretDocs.includes('SEC_06')) {
            list.push({ label: '📂 Báo cáo tàu ma', onClick: () => { addSecretDoc('SEC_06'); updateUI(); } });
          }
        }

        if (state.CurrentMap === 'MAP_04') {
          const nextDoc = ['DOC_001', 'DOC_002', 'DOC_003', 'DOC_004'].find(d => !state.CoreDocs.includes(d));
          if (nextDoc) {
            list.push({
              label: `📄 Thu thập Hồ sơ Echo (${state.CoreDocs.length}/4)`,
              accent: 'teal',
              onClick: () => {
                addCoreDoc(nextDoc);
                setDialogue('PROJECT ECHO', CORE_DOCS[nextDoc].text);
                if (state.CoreDocs.length === 4 && state.CurrentQuest === 'Q005') {
                  advanceQuest('Q006');
                } else {
                  updateUI();
                }
              }
            });
          }
          if (state.CoreDocs.length === 4 && !F.cctvSurvived) {
            list.push({
              label: '📹 Kiểm tra Phòng CCTV',
              accent: 'red',
              onClick: () => {
                Stealth.start(8.5, () => {
                  F.cctvSurvived = true;
                  setDialogue('ETHAN', 'Mình vừa thấy bóng người đó trên màn hình CCTV... rồi hắn xuất hiện ngay ngoài cửa!');
                  advanceQuest('Q007');
                });
              }
            });
          }
          if (F.cctvSurvived && !F.pcUnlocked) {
            list.push({
              label: '💻 Mở Máy tính Phòng bị lãng quên',
              accent: 'amber',
              onClick: () => openComputerPuzzleModal()
            });
          }
          if (F.pcUnlocked && !F.corridorSurvived) {
            list.push({
              label: '🚪 Băng qua Hành lang biến đổi',
              accent: 'red',
              onClick: () => {
                Stealth.start(10.0, () => {
                  F.corridorSurvived = true;
                  F.undergroundUnlocked = true;
                  addItem('ITEM_009');
                  setDialogue('ETHAN', 'Thoát rồi! Mình nhặt được Thẻ Truy Cập Máy Chủ để xuống Cơ sở ngầm.');
                  advanceQuest('Q009');
                });
              }
            });
          }
          if (!state.SecretDocs.includes('SEC_07')) {
            list.push({ label: '📂 Bản ghi xóa Ethan', onClick: () => { addSecretDoc('SEC_07'); updateUI(); } });
          }
          if (!state.SecretDocs.includes('SEC_08')) {
            list.push({ label: '📂 Ghi chú mật khẩu Alice', onClick: () => { addSecretDoc('SEC_08'); updateUI(); } });
          }
        }

        if (state.CurrentMap === 'MAP_05') {
          if (!hasItem('ITEM_007')) {
            list.push({
              label: '🎙️ Nhặt Máy ghi âm Dr. Hale',
              accent: 'teal',
              onClick: () => {
                addItem('ITEM_007');
                setDialogue('ETHAN', 'Máy ghi âm của Dr. Victor Hale. Mở Túi đồ để nghe đủ 3 bản ghi âm.');
                updateUI();
              }
            });
          }
          if (state.AudioLogsHeard.length >= 3 && !F.ethan127Confronted) {
            list.push({
              label: '🧠 Vào Phòng Lưu Trữ Ký Ức',
              accent: 'amber',
              onClick: () => {
                F.ethan127Confronted = true;
                triggerGlitch(700);
                AudioEngine.playHorrorSting();
                addItem('ITEM_011');
                setDialogue('HỆ THỐNG MÁY CHỦ', 'XÁC THỰC CHỦ THỂ: ETHAN_127. TỶ LỆ TƯƠNG ĐỒNG KÝ ỨC: 98.4%. BẢN GỐC: ĐÃ MẤT NĂM 2016.');
                advanceQuest('Q011');
              }
            });
          }
          if (F.ethan127Confronted && !hasItem('ITEM_010')) {
            list.push({
              label: '📓 Nhặt Nhật ký cuối Dr. Hale',
              accent: 'teal',
              onClick: () => {
                addItem('ITEM_010');
                F.controlRoomUnlocked = true;
                setDialogue('ETHAN', 'Nhật ký cuối của Dr. Hale. Hãy đọc nó trong Túi đồ rồi tiến vào Phòng điều khiển.');
                advanceQuest('Q012');
              }
            });
          }
          if (!state.SecretDocs.includes('SEC_09')) {
            list.push({ label: '📂 Nhật ký bản sao #044', onClick: () => { addSecretDoc('SEC_09'); updateUI(); } });
          }
          if (!state.SecretDocs.includes('SEC_10')) {
            list.push({ label: '📂 Báo cáo The Operator', onClick: () => { addSecretDoc('SEC_10'); updateUI(); } });
          }
          if (!state.SecretDocs.includes('SEC_11')) {
            list.push({ label: '📂 Sơ đồ Lõi Ký Ức', onClick: () => { addSecretDoc('SEC_11'); updateUI(); } });
          }
        }

        if (state.CurrentMap === 'MAP_06') {
          if (!state.SecretDocs.includes('SEC_12')) {
            list.push({ label: '📂 Lời nhắn cuối Dr. Hale', onClick: () => { addSecretDoc('SEC_12'); updateUI(); } });
          }
          list.push({
            label: '⚡ Tương tác Máy Phát Trung Tâm',
            accent: 'amber',
            onClick: () => openFinalChoiceModal()
          });
        }

        return list;
      }

      function renderHotspots() {
        el.hotspots.innerHTML = '';
        if (Stealth.active) return;

        const spots = getHotspotsForCurrentMap();
        spots.forEach(s => {
          const btn = document.createElement('button');
          btn.type = 'button';
          let colorClass = 'bg-slate-900/90 border-slate-600/80 text-slate-100 hover:border-teal-400';
          if (s.accent === 'teal') colorClass = 'bg-teal-950/90 border-teal-400/80 text-teal-100';
          if (s.accent === 'amber') colorClass = 'bg-amber-950/90 border-amber-400/80 text-amber-100';
          if (s.accent === 'red') colorClass = 'bg-red-950/90 border-red-500/80 text-red-100';
          btn.className = `hotspot-btn px-3 py-2 rounded-xl border text-xs font-medium shadow-lg backdrop-blur-md ${colorClass}`;
          btn.textContent = s.label;
          btn.onclick = () => {
            AudioEngine.init();
            s.onClick();
          };
          el.hotspots.appendChild(btn);
        });
      }

      function updateUI() {
        const map = MAPS[state.CurrentMap];
        const q = QUESTS_INFO[state.CurrentQuest];
        el.hudChapter.textContent = `CH0${state.CurrentChapter}`;
        el.hudLocation.textContent = map ? map.name : 'Blackmoor';
        el.hudQuest.textContent = q ? `${state.CurrentQuest}: ${q.desc}` : '';

        el.pillFlash.textContent = state.HasFlashlight
          ? (state.FlashlightOn ? '🔦 Đang bật' : '🔦 Đang tắt')
          : '🔦 Chưa có';
        el.pillSecrets.textContent = `📂 Bí mật: ${state.SecretDocs.length}/12`;

        if (state.IsHiding) {
          el.pillStealth.classList.remove('hidden');
          el.stealthIcon.textContent = '👁️';
          el.stealthLabel.textContent = 'Đang ẩn';
          el.btnStealthToggle.classList.add('border-emerald-500', 'bg-emerald-950/60');
        } else {
          el.pillStealth.classList.add('hidden');
          el.stealthIcon.textContent = state.FlashlightOn ? '🔦' : '🌑';
          el.stealthLabel.textContent = Stealth.active ? 'Ẩn nấp!' : 'Đèn / Ẩn';
          el.btnStealthToggle.classList.remove('border-emerald-500', 'bg-emerald-950/60');
        }

        renderHotspots();
      }

      // ============================================================
      // 8. MODALS (MAP, RADIO, INVENTORY, DOCS, PUZZLES, ENDINGS)
      // ============================================================
      function openModal(title, htmlContent) {
        el.modalTitle.textContent = title;
        el.modalBody.innerHTML = htmlContent;
        el.modalOverlay.classList.remove('hidden');
      }

      function closeModal() {
        el.modalOverlay.classList.add('hidden');
      }

      function isMapUnlocked(mapId) {
        const F = state.Flags;
        if (mapId === 'MAP_01') return true;
        if (mapId === 'MAP_02') return F.villageUnlocked;
        if (mapId === 'MAP_03') return F.lighthouseUnlocked;
        if (mapId === 'MAP_04') return F.researchUnlocked;
        if (mapId === 'MAP_05') return F.undergroundUnlocked;
        if (mapId === 'MAP_06') return F.controlRoomUnlocked;
        return false;
      }

      function openMapModal() {
        const rows = Object.values(MAPS).map(m => {
          const unlocked = isMapUnlocked(m.id);
          const current = state.CurrentMap === m.id;
          const mapSecrets = SECRET_DOCS_DB.filter(s => s.map === m.id);
          const foundCount = mapSecrets.filter(s => state.SecretDocs.includes(s.id)).length;
          return `
            <button data-goto="${m.id}" ${!unlocked ? 'disabled' : ''} class="w-full text-left p-3 rounded-xl border transition ${
              current ? 'bg-teal-950/60 border-teal-400' :
              unlocked ? 'bg-slate-900 border-slate-700 hover:border-teal-500' :
              'bg-slate-950 border-slate-800/60 opacity-50 cursor-not-allowed'
            }">
              <div class="flex items-center justify-between">
                <span class="font-semibold text-slate-100">${unlocked ? '📍' : '🔒'} ${m.name}</span>
                <span class="font-mono-tech text-[10px] text-teal-300">Bí mật ${foundCount}/${mapSecrets.length}</span>
              </div>
              <p class="text-xs text-slate-400 mt-0.5">${m.sub}</p>
            </button>
          `;
        }).join('');

        openModal('Bản đồ đảo Blackmoor', `<div class="space-y-2">${rows}</div>`);
        el.modalBody.querySelectorAll('[data-goto]').forEach(btn => {
          btn.onclick = () => {
            const target = btn.getAttribute('data-goto');
            state.CurrentMap = target;
            AudioEngine.playBeep(480, 0.08);
            closeModal();
            setDialogue('VỊ TRÍ', `Đã di chuyển đến ${MAPS[target].name} — ${MAPS[target].sub}.`);
            saveGame();
            updateUI();
          };
        });
      }

      function openRadioModal() {
        if (!state.HasRadio) {
          showToast('Bạn chưa tìm thấy máy thu vô tuyến ở Bến tàu!');
          return;
        }
        el.radioDot.classList.add('hidden');
        openModal('Máy thu vô tuyến • FM', `
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-4 text-center space-y-3">
            <div class="font-mono-tech text-3xl font-bold text-teal-300" id="radio-freq-display">${state.RadioFreq.toFixed(1)} MHz</div>
            <input id="radio-range" type="range" min="88.0" max="108.0" step="0.1" value="${state.RadioFreq.toFixed(1)}" class="radio-slider" />
            <div class="flex justify-between text-[10px] font-mono-tech text-slate-500">
              <span>88.0</span><span>98.0</span><span>104.2</span><span>108.0</span>
            </div>
            <div id="radio-signal-box" class="mt-3 p-3 rounded-lg bg-slate-950 border border-slate-800 text-left min-h-[76px]">
              <div id="radio-sig-speaker" class="font-mono-tech text-[10px] text-slate-400 uppercase">NHIỄU SÓNG</div>
              <p id="radio-sig-text" class="text-xs text-slate-300 mt-1">...krrrrr... không có tín hiệu rõ ràng...</p>
            </div>
          </div>
        `);

        const slider = document.getElementById('radio-range');
        const freqDisplay = document.getElementById('radio-freq-display');
        const sigSpeaker = document.getElementById('radio-sig-speaker');
        const sigText = document.getElementById('radio-sig-text');

        function evaluateFreq(val) {
          state.RadioFreq = val;
          freqDisplay.textContent = `${val.toFixed(1)} MHz`;
          const match = RADIO_CHANNELS.find(c => Math.abs(c.freq - val) <= c.tol);
          if (match) {
            sigSpeaker.textContent = match.speaker;
            sigSpeaker.className = 'font-mono-tech text-[10px] text-teal-400 uppercase font-bold';
            sigText.textContent = match.text;
            AudioEngine.playBeep(820, 0.06, 'sine', 0.05);

            if (match.freq === 104.2 && state.Flags.lighthousePowered && !state.Flags.radio1042Tuned) {
              state.Flags.radio1042Tuned = true;
              state.Flags.researchUnlocked = true;
              addItem('ITEM_006');
              advanceQuest('Q005');
              setDialogue('ALICE (104.2 MHz)', '“Ethan! Thẻ nhân viên của em nằm trong hộp tín hiệu hải đăng. Đến Trạm Nghiên Cứu đi!”');
            }
          } else {
            sigSpeaker.textContent = 'NHIỄU SÓNG';
            sigSpeaker.className = 'font-mono-tech text-[10px] text-slate-500 uppercase';
            sigText.textContent = '...krrrrr... shhhhh...';
          }
        }

        evaluateFreq(state.RadioFreq);
        slider.oninput = (e) => {
          AudioEngine.playStaticBurst(0.04, 0.03);
          evaluateFreq(parseFloat(e.target.value));
        };
      }

      function openInventoryModal() {
        if (state.Inventory.length === 0) {
          openModal('Túi đồ', '<p class="text-slate-400 text-xs text-center py-6">Túi đồ đang trống.</p>');
          return;
        }
        const html = state.Inventory.map(id => {
          const item = ITEMS_DB[id];
          return `
            <div class="p-3 rounded-xl bg-slate-900 border border-slate-800 flex items-start justify-between gap-3">
              <div>
                <div class="font-semibold text-slate-100 text-xs">${item.icon} ${item.name}</div>
                <p class="text-[11px] text-slate-400 mt-1">${item.desc}</p>
              </div>
              ${item.usable ? `<button data-use="${id}" class="shrink-0 px-2.5 py-1.5 rounded-lg bg-teal-600/90 hover:bg-teal-500 text-slate-950 font-bold text-[11px]">${item.actionLabel}</button>` : ''}
            </div>
          `;
        }).join('');

        openModal('Túi đồ', `<div class="space-y-2">${html}</div>`);
        el.modalBody.querySelectorAll('[data-use]').forEach(btn => {
          btn.onclick = () => useItem(btn.getAttribute('data-use'));
        });
      }

      function useItem(id) {
        if (id === 'ITEM_001') {
          let idx = 0;
          function renderPhoto() {
            const p = CAMERA_PHOTOS[idx];
            if (!state.PhotosViewed.includes(p.id)) state.PhotosViewed.push(p.id);
            AudioEngine.playShutter();
            openModal('Old Camera • 5 Bức ảnh', `
              <div class="space-y-3 text-center">
                <div class="p-6 rounded-xl bg-slate-900 border border-slate-700 font-mono-tech">
                  <div class="text-xs text-teal-400">${p.label}</div>
                  <div class="text-3xl my-4 tracking-widest">${'👤'.repeat(Math.min(p.count, 6))}${p.count > 6 ? ' +' + (p.count - 6) : ''}</div>
                  <p class="text-xs text-slate-300 leading-relaxed">${p.note}</p>
                </div>
                <div class="flex gap-2">
                  <button id="ph-prev" class="flex-1 py-2 rounded-lg bg-slate-800 text-xs">◂ Trước</button>
                  <button id="ph-next" class="flex-1 py-2 rounded-lg bg-teal-600 text-slate-950 font-bold text-xs">Tiếp ▸ (${idx + 1}/5)</button>
                </div>
              </div>
            `);
            if (state.PhotosViewed.length === 5 && state.CurrentQuest === 'Q002') {
              triggerGlitch(500);
              advanceQuest('Q003');
            }
            document.getElementById('ph-prev').onclick = () => { idx = (idx + 4) % 5; renderPhoto(); };
            document.getElementById('ph-next').onclick = () => { idx = (idx + 1) % 5; renderPhoto(); };
          }
          renderPhoto();
        } else if (id === 'ITEM_007') {
          const logsHtml = AUDIO_LOGS.map(l => {
            const heard = state.AudioLogsHeard.includes(l.id);
            return `
              <div class="p-3 rounded-xl bg-slate-900 border ${heard ? 'border-teal-700/70' : 'border-slate-800'} space-y-1.5">
                <div class="flex items-center justify-between">
                  <span class="font-mono-tech text-xs text-teal-300">${l.title}</span>
                  <button data-play-log="${l.id}" class="px-2 py-1 rounded bg-teal-600 text-slate-950 font-bold text-[10px]">▶ Nghe</button>
                </div>
                <p class="text-xs text-slate-300 leading-relaxed">${l.text}</p>
              </div>
            `;
          }).join('');
          openModal('Audio Recorder • Dr. Hale', `<div class="space-y-2.5">${logsHtml}</div>`);
          el.modalBody.querySelectorAll('[data-play-log]').forEach(btn => {
            btn.onclick = () => {
              const lid = btn.getAttribute('data-play-log');
              if (!state.AudioLogsHeard.includes(lid)) state.AudioLogsHeard.push(lid);
              AudioEngine.playStaticBurst(0.2, 0.06);
              showToast(`🎙️ Đã nghe ${state.AudioLogsHeard.length}/3 bản ghi âm`);
              if (state.AudioLogsHeard.length === 3 && state.CurrentQuest === 'Q009') {
                advanceQuest('Q010');
              }
              saveGame();
            };
          });
        } else if (id === 'ITEM_008') {
          state.Flags.medicalRead = true;
          openModal('Medical Report • 2016', `
            <div class="p-3 rounded-xl bg-slate-900 border border-slate-700 font-mono-tech text-xs space-y-2 text-slate-200">
              <div class="text-amber-300 font-bold">BỆNH ÁN KHẨN CẤP — 14/12/2016</div>
              <p>Bệnh nhân: Alice Cole & Ethan Cole.</p>
              <p>Chẩn đoán: Tổn thương cộng hưởng điện từ sau sự cố máy phát 104.2 MHz. Cả hai đã ngừng tim tại Phòng thí nghiệm A.</p>
              <p class="text-red-400">Ghi chú Dr. Hale: Ký ức của họ vẫn còn tồn tại trong máy chủ trung tâm.</p>
            </div>
          `);
          saveGame();
        } else if (id === 'ITEM_010') {
          state.Flags.diaryRead = true;
          openModal("Dr. Hale's Final Diary", `
            <div class="p-3 rounded-xl bg-slate-900 border border-slate-700 text-xs space-y-2 text-slate-200 leading-relaxed">
              <p>“Tôi đã sai khi cố giữ họ lại bằng sóng điện từ. Mỗi lần ETHAN tỉnh dậy trên bến tàu, cậu ấy chỉ đang lặp lại ngày cuối cùng trước khi sự cố xảy ra.”</p>
              <p>“Phòng điều khiển đã mở. Cậu có thể phá hủy máy phát, hoặc hòa vào nó... Nhưng nếu cậu mang đủ <b>12 hồ sơ bí mật</b>, cậu sẽ thấy lối vào Lõi Ký Ức thật sự.”</p>
            </div>
          `);
          saveGame();
        }
      }

      function openDocsModal() {
        const coreHtml = Object.values(CORE_DOCS).map(d => {
          const has = state.CoreDocs.includes(d.id);
          return `
            <div class="p-2.5 rounded-lg border ${has ? 'bg-slate-900 border-teal-800/70' : 'bg-slate-950 border-slate-800 opacity-45'}">
              <div class="font-mono-tech text-[11px] text-teal-300">${has ? d.title : '??? (Chưa thu thập)'}</div>
              ${has ? `<p class="text-xs text-slate-300 mt-1">${d.text}</p>` : ''}
            </div>
          `;
        }).join('');

        const secHtml = SECRET_DOCS_DB.map(s => {
          const has = state.SecretDocs.includes(s.id);
          return `
            <div class="p-2.5 rounded-lg border ${has ? 'bg-slate-900 border-amber-800/60' : 'bg-slate-950 border-slate-800 opacity-40'}">
              <div class="font-mono-tech text-[11px] text-amber-300">${has ? s.title : `${s.id} — Chưa tìm thấy`}</div>
              ${has ? `<p class="text-xs text-slate-300 mt-1">${s.text}</p>` : ''}
            </div>
          `;
        }).join('');

        openModal(`Hồ sơ (${state.CoreDocs.length}/4 Echo • ${state.SecretDocs.length}/12 Bí mật)`, `
          <div class="space-y-3">
            <div class="font-mono-tech text-[11px] text-slate-400 uppercase">Tài liệu Project Echo</div>
            <div class="space-y-2">${coreHtml}</div>
            <div class="font-mono-tech text-[11px] text-slate-400 uppercase pt-2">Hồ sơ bí mật (Mở khóa Secret Ending)</div>
            <div class="space-y-2">${secHtml}</div>
          </div>
        `);
      }

      function openComputerPuzzleModal() {
        openModal('Máy tính • Phòng bị lãng quên', `
          <div class="space-y-3">
            <p class="text-xs text-slate-300">Nhập mật khẩu để giải mã hồ sơ năm 2016. <i>(Gợi ý: Tên em gái + năm xảy ra sự cố, viết liền không dấu)</i></p>
            <input id="pc-pass" type="text" placeholder="VD: ALICE2016" class="w-full px-3 py-2.5 rounded-xl bg-slate-900 border border-slate-700 text-teal-300 font-mono-tech text-sm uppercase outline-none focus:border-teal-400" />
            <button id="pc-submit" class="w-full py-2.5 rounded-xl bg-teal-500 text-slate-950 font-bold text-xs">GIẢI MÃ HỆ THỐNG</button>
          </div>
        `);
        document.getElementById('pc-submit').onclick = () => {
          const val = (document.getElementById('pc-pass').value || '').trim().toUpperCase();
          if (val === 'ALICE2016') {
            state.Flags.pcUnlocked = true;
            addItem('ITEM_008');
            closeModal();
            setDialogue('MÁY TÍNH', 'Giải mã thành công! Hồ sơ y tế 2016 đã được tải xuống Túi đồ.');
            advanceQuest('Q008');
          } else {
            AudioEngine.playStaticBurst(0.2, 0.08);
            showToast('❌ Sai mật khẩu! Gợi ý: ALICE2016');
          }
        };
      }

      function openFinalChoiceModal() {
        const canSecret = state.SecretDocs.length >= 12 && hasItem('ITEM_011');
        openModal('THE FINAL CHOICE • 104.2 MHz', `
          <div class="space-y-3">
            <p class="text-xs text-slate-300 leading-relaxed">
              Lõi máy phát trung tâm đang rung lên ở tần số 104.2 MHz. Giọng nói của Alice vang lên từ mọi hướng. Bạn sẽ chọn kết thúc nào cho <b>ETHAN_127</b>?
            </p>
            <button id="end-a" class="w-full text-left p-3 rounded-xl bg-red-950/60 border border-red-600/70 hover:bg-red-900/60">
              <div class="font-bold text-red-300 text-xs">ENDING A: PHÁ HỦY MÁY PHÁT</div>
              <p class="text-[11px] text-slate-300 mt-0.5">Ngắt nguồn hoàn toàn để chấm dứt thí nghiệm Project Echo.</p>
            </button>
            <button id="end-b" class="w-full text-left p-3 rounded-xl bg-amber-950/60 border border-amber-500/70 hover:bg-amber-900/60">
              <div class="font-bold text-amber-300 text-xs">ENDING B: KÍCH HOẠT TẦN SỐ 104.2 MHz</div>
              <p class="text-[11px] text-slate-300 mt-0.5">Chấp nhận ở lại trong thế giới ký ức cùng Alice.</p>
            </button>
            <button id="end-c" ${!canSecret ? 'disabled' : ''} class="w-full text-left p-3 rounded-xl border ${canSecret ? 'bg-teal-950/70 border-teal-400 hover:bg-teal-900/70' : 'bg-slate-900 border-slate-800 opacity-45 cursor-not-allowed'}">
              <div class="font-bold text-teal-300 text-xs">SECRET ENDING C: BƯỚC VÀO LÕI KÝ ỨC ${canSecret ? '✓' : '(Cần 12/12 Bí mật)'}</div>
              <p class="text-[11px] text-slate-300 mt-0.5">Dùng Mảnh Ký Ức và 12 hồ sơ để giải thoát cả hai khỏi vòng lặp.</p>
            </button>
          </div>
        `);

        document.getElementById('end-a').onclick = () => showEnding('A', 'ENDING A — VÒNG LẶP VÔ TẬN', 'Máy phát nổ tung trong ánh chớp trắng. Bóng tối ập xuống... Và rồi tiếng sóng biển lại vang lên. Bạn mở mắt trên một chiếc thuyền nhỏ, tay cầm chiếc radio đang phát tần số 104.2 MHz.');
        document.getElementById('end-b').onclick = () => showEnding('B', 'ENDING B — TẦN SỐ CUỐI CÙNG', 'Ánh sáng xanh lam nuốt chửng phòng điều khiển. Tiếng nhiễu sóng tan biến, chỉ còn lại bến tàu đầy nắng năm 2016 và nụ cười của Alice. Bạn không bao giờ rời khỏi Blackmoor nữa.');
        if (canSecret) {
          document.getElementById('end-c').onclick = () => showEnding('C', 'SECRET ENDING — GIẢI THOÁT KHỎI PROJECT ECHO', '12 mảnh sự thật hòa vào Lõi Ký Ức. Tần số 104.2 MHz tắt lịm vĩnh viễn. The Operator tan thành ánh sáng. Lần đầu tiên sau 10 năm, ký ức của Ethan và Alice thực sự được yên nghỉ.');
        }
      }

      function showEnding(code, title, desc) {
        state.Flags.endingReached = code;
        saveGame();
        AudioEngine.playHorrorSting();
        openModal(title, `
          <div class="text-center space-y-4 py-3">
            <div class="font-mono-tech text-xs text-teal-400 tracking-widest">THE LAST FREQUENCY • COMPLETED</div>
            <p class="text-sm text-slate-200 leading-relaxed">${desc}</p>
            <div class="text-xs font-mono-tech text-slate-400">Hồ sơ bí mật: ${state.SecretDocs.length}/12</div>
            <button id="btn-play-again" class="w-full py-3 rounded-xl bg-teal-500 text-slate-950 font-bold text-xs">CHƠI LẠI TỪ ĐẦU</button>
          </div>
        `);
        document.getElementById('btn-play-again').onclick = () => {
          localStorage.removeItem(SAVE_KEY);
          location.reload();
        };
      }

      // ============================================================
      // 9. INTRO CUTSCENE & EVENT BINDINGS
      // ============================================================
      const INTRO_LINES = [
        { tag: '14/12/2026 • 02:14 AM', text: '“Ethan... nếu anh nghe thấy tín hiệu này... đừng đến trễ...”' },
        { tag: 'RADIO STATIC • 104.2 MHz', text: 'Giọng nói đó là của Alice — em gái bạn, người đã mất tích 10 năm trước trên đảo Blackmoor.' },
        { tag: 'BLACKMOOR DOCK • CH01', text: 'Chiếc thuyền máy vừa cập bến trong màn sương dày đặc. Hòn đảo hoàn toàn im lặng...' }
      ];

      function playIntroCutscene() {
        let step = 0;
        el.cutsceneScreen.classList.remove('hidden');
        function renderStep() {
          el.cutsceneTag.textContent = INTRO_LINES[step].tag;
          el.cutsceneText.textContent = INTRO_LINES[step].text;
          AudioEngine.playStaticBurst(0.25, 0.06);
        }
        renderStep();
        el.btnCutsceneNext.onclick = () => {
          step++;
          if (step < INTRO_LINES.length) {
            renderStep();
          } else {
            el.cutsceneScreen.classList.add('hidden');
            state.Flags.introDone = true;
            saveGame();
            setDialogue('ETHAN', 'Mình đã tới Bến tàu Blackmoor. Cần tìm đèn pin và máy thu vô tuyến trước khi trời tối hẳn.');
            updateUI();
          }
        };
      }

      // Dock & Header buttons
      document.querySelectorAll('.dock-btn').forEach(btn => {
        btn.onclick = () => {
          AudioEngine.init();
          if (Stealth.active) {
            showToast('⚠ Đang bị truy đuổi! Hãy tập trung ẩn nấp!');
            return;
          }
          const tab = btn.getAttribute('data-tab');
          if (tab === 'map') openMapModal();
          if (tab === 'radio') openRadioModal();
          if (tab === 'inventory') openInventoryModal();
          if (tab === 'docs') openDocsModal();
        };
      });

      el.btnStealthToggle.onclick = () => {
        AudioEngine.init();
        if (Stealth.active) {
          state.FlashlightOn = false;
          state.IsHiding = !state.IsHiding;
          AudioEngine.playBeep(state.IsHiding ? 320 : 480, 0.07);
        } else {
          if (!state.HasFlashlight) {
            showToast('Bạn chưa nhặt đèn pin!');
            return;
          }
          state.FlashlightOn = !state.FlashlightOn;
          AudioEngine.playBeep(state.FlashlightOn ? 640 : 420, 0.06);
        }
        updateUI();
      };

      el.btnMute.onclick = () => {
        AudioEngine.init();
        AudioEngine.setMuted(!AudioEngine.muted);
        el.btnMute.textContent = AudioEngine.muted ? '🔇' : '🔊';
      };

      el.btnMenu.onclick = () => {
        openModal('Menu hệ thống', `
          <div class="space-y-2.5">
            <button id="m-save" class="w-full py-2.5 rounded-xl bg-teal-600 text-slate-950 font-bold text-xs">💾 Lưu tiến trình</button>
            <button id="m-reset" class="w-full py-2.5 rounded-xl bg-red-950 border border-red-700 text-red-200 font-semibold text-xs">🗑️ Xóa bản lưu & Chơi lại</button>
            <div class="p-3 rounded-xl bg-slate-900 border border-slate-800 text-[11px] text-slate-400 space-y-1">
              <div class="font-bold text-slate-200">Hướng dẫn nhanh:</div>
              <p>• Chạm & kéo trên màn hình để soi đèn pin.</p>
              <p>• Dùng thanh dưới để mở Bản đồ, Radio, Túi đồ, Hồ sơ.</p>
              <p>• Khi <b>The Operator</b> xuất hiện, tắt đèn pin và bấm <b>Ẩn nấp</b>.</p>
            </div>
          </div>
        `);
        document.getElementById('m-save').onclick = () => { saveGame(false); closeModal(); };
        document.getElementById('m-reset').onclick = () => {
          localStorage.removeItem(SAVE_KEY);
          location.reload();
        };
      };

      el.modalClose.onclick = closeModal;
      el.modalOverlay.onclick = (e) => { if (e.target === el.modalOverlay) closeModal(); };

      // Title screen actions
      if (localStorage.getItem(SAVE_KEY)) {
        el.btnContinue.classList.remove('hidden');
      }

      el.btnStartNew.onclick = () => {
        AudioEngine.init();
        state = createInitialState();
        el.titleScreen.classList.add('hidden');
        playIntroCutscene();
      };

      el.btnContinue.onclick = () => {
        AudioEngine.init();
        if (loadGame()) {
          el.titleScreen.classList.add('hidden');
          updateUI();
          showToast('Đã tải bản lưu trước đó');
        }
      };

      // Boot
      window.addEventListener('resize', resizeCanvas);
      resizeCanvas();
      requestAnimationFrame(drawScene);
      updateUI();
    })();
  </script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated index.html successfully. Size:", len(html_content), "bytes")