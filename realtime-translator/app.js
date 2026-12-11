/* BicaraKu — Real-Time Voice Translator
   Bicara Indonesia -> Dunia mendengar English (dan 20+ bahasa lain)
   Teknologi: Web Speech API (Recognition + Synthesis) + Translation API gratis
*/

const LANGUAGES = [
  { code:'id', rec:'id-ID', name:'Bahasa Indonesia', flag:'🇮🇩' },
  { code:'en', rec:'en-US', name:'English (US)', flag:'🇺🇸' },
  { code:'en-GB', rec:'en-GB', name:'English (UK)', flag:'🇬🇧' },
  { code:'es', rec:'es-ES', name:'Español', flag:'🇪🇸' },
  { code:'fr', rec:'fr-FR', name:'Français', flag:'🇫🇷' },
  { code:'de', rec:'de-DE', name:'Deutsch', flag:'🇩🇪' },
  { code:'ja', rec:'ja-JP', name:'日本語', flag:'🇯🇵' },
  { code:'ko', rec:'ko-KR', name:'한국어', flag:'🇰🇷' },
  { code:'zh', rec:'zh-CN', name:'中文 (Mandarin)', flag:'🇨🇳' },
  { code:'ar', rec:'ar-SA', name:'العربية', flag:'🇸🇦' },
  { code:'hi', rec:'hi-IN', name:'हिन्दी', flag:'🇮🇳' },
  { code:'pt', rec:'pt-BR', name:'Português', flag:'🇧🇷' },
  { code:'it', rec:'it-IT', name:'Italiano', flag:'🇮🇹' },
  { code:'nl', rec:'nl-NL', name:'Nederlands', flag:'🇳🇱' },
  { code:'ru', rec:'ru-RU', name:'Русский', flag:'🇷🇺' },
  { code:'tr', rec:'tr-TR', name:'Türkçe', flag:'🇹🇷' },
  { code:'th', rec:'th-TH', name:'ไทย', flag:'🇹🇭' },
  { code:'vi', rec:'vi-VN', name:'Tiếng Việt', flag:'🇻🇳' },
  { code:'ms', rec:'ms-MY', name:'Bahasa Melayu', flag:'🇲🇾' },
  { code:'jv', rec:'jv-ID', name:'Basa Jawa', flag:'🇮🇩' },
  { code:'su', rec:'su-ID', name:'Basa Sunda', flag:'🇮🇩' },
];

const DEMO_PHRASES = [
  'Halo, nama saya Setyo. Saya senang bertemu dengan Anda hari ini.',
  'Terima kasih banyak atas waktu Anda. Saya sangat menghargainya.',
  'Bisakah kita berbicara tentang proyek ini lebih lanjut?',
  'Saya ingin belajar bahasa Inggris agar bisa berkomunikasi dengan dunia.',
  'Cuaca hari ini sangat cerah dan indah. Bagaimana kabar Anda?',
  'Saya berasal dari Indonesia, dan saya bangga bisa berbicara dengan Anda.',
  'Apakah Anda punya waktu untuk diskusi singkat besok pagi?',
  'Saya berharap kita bisa bekerja sama di masa depan.',
];

const $ = (id) => document.getElementById(id);
const els = {
  sourceLang: $('sourceLang'),
  targetLang: $('targetLang'),
  swapBtn: $('swapBtn'),
  micBtn: $('micBtn'),
  micIcon: $('micIcon'),
  micStatus: $('micStatus'),
  pulseRing: $('pulseRing'),
  wave: $('wave'),
  liveBox: $('liveBox'),
  liveOriginal: $('liveOriginal'),
  liveTranslated: $('liveTranslated'),
  liveSpeaking: $('liveSpeaking'),
  autoSpeak: $('autoSpeak'),
  continuousMode: $('continuousMode'),
  interruptMode: $('interruptMode'),
  stopSpeakBtn: $('stopSpeakBtn'),
  clearBtn: $('clearBtn'),
  downloadBtn: $('downloadBtn'),
  voiceSelect: $('voiceSelect'),
  rateRange: $('rateRange'),
  pitchRange: $('pitchRange'),
  rateVal: $('rateVal'),
  pitchVal: $('pitchVal'),
  testVoiceBtn: $('testVoiceBtn'),
  demoList: $('demoList'),
  history: $('history'),
  emptyState: $('emptyState'),
  statCount: $('statCount'),
  statWords: $('statWords'),
  liveBadge: $('liveBadge'),
  liveBadgeText: $('liveBadgeText'),
  flowSourceDesc: $('flowSourceDesc'),
  flowTargetDesc: $('flowTargetDesc'),
  compatBox: $('compatBox'),
  toast: $('toast'),
};

let recognition = null;
let isListening = false;
let shouldKeepListening = false;
let history = [];
let translateSeq = 0;
let interimTimer = null;
let voices = [];
let restartTimer = null;

// ---------- Init language selects ----------
function fillLanguages() {
  const opts = LANGUAGES.map(l => `<option value="${l.code}">${l.flag} ${l.name}</option>`).join('');
  els.sourceLang.innerHTML = opts;
  els.targetLang.innerHTML = opts;
  els.sourceLang.value = 'id';
  els.targetLang.value = 'en';
  updateFlowDesc();
}
function langByCode(code){ return LANGUAGES.find(l=>l.code===code) || LANGUAGES[0]; }
function updateFlowDesc(){
  const s = langByCode(els.sourceLang.value);
  const t = langByCode(els.targetLang.value);
  els.flowSourceDesc.textContent = `${s.flag} ${s.name}`;
  els.flowTargetDesc.textContent = `${t.flag} ${t.name}`;
  if (recognition) recognition.lang = s.rec;
}
fillLanguages();

// Presets
document.querySelectorAll('[data-preset]').forEach(btn=>{
  btn.addEventListener('click', ()=>{
    const [a,b] = btn.dataset.preset.split('-');
    els.sourceLang.value = a;
    els.targetLang.value = b;
    updateFlowDesc();
    loadVoices();
    toast(`Bahasa diubah: ${langByCode(a).name} → ${langByCode(b).name}`);
  });
});

els.sourceLang.addEventListener('change', ()=>{ updateFlowDesc(); });
els.targetLang.addEventListener('change', ()=>{ updateFlowDesc(); loadVoices(); });
els.swapBtn.addEventListener('click', ()=>{
  const a = els.sourceLang.value;
  els.sourceLang.value = els.targetLang.value;
  els.targetLang.value = a;
  updateFlowDesc(); loadVoices();
  toast('Bahasa ditukar ⇄');
});

// ---------- Toast ----------
let toastTimer;
function toast(msg){
  els.toast.textContent = msg;
  els.toast.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(()=> els.toast.classList.remove('show'), 2600);
}

// ---------- Compatibility check ----------
function checkCompat(){
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const hasSR = !!SR;
  const hasSS = 'speechSynthesis' in window;
  const isSecure = window.isSecureContext;
  let html = '';
  if (hasSR && hasSS && isSecure) {
    html = `<div class="compat ok">✅ Perangkat kamu mendukung penerjemahan suara real-time. Gunakan Chrome/Edge untuk akurasi terbaik. Izin mic akan diminta saat pertama kali menekan tombol mic.</div>`;
  } else if (!hasSR) {
    html = `<div class="compat warn">⚠️ Browser ini belum mendukung pengenalan suara (Speech Recognition). <strong>Gunakan Google Chrome atau Microsoft Edge</strong> di desktop/Android untuk fitur mic. Mode <strong>Coba Tanpa Mic</strong> tetap bisa dipakai di browser apa pun.</div>`;
  } else if (!isSecure) {
    html = `<div class="compat warn">⚠️ Fitur mic membutuhkan koneksi aman (HTTPS atau localhost). Jika kamu membuka file lokal, mic mungkin diblokir browser. Mode demo tetap berfungsi.</div>`;
  } else {
    html = `<div class="compat warn">⚠️ Sebagian fitur tidak tersedia di browser ini. Mode demo tetap berfungsi.</div>`;
  }
  els.compatBox.innerHTML = html;
  return hasSR;
}
const hasRecognition = checkCompat();

// ---------- Voices ----------
function loadVoices(){
  voices = window.speechSynthesis ? window.speechSynthesis.getVoices() : [];
  const target = els.targetLang.value;
  const filtered = voices.filter(v => v.lang && v.lang.toLowerCase().startsWith(target.split('-')[0].toLowerCase()));
  const list = filtered.length ? filtered : voices;
  els.voiceSelect.innerHTML = `<option value="">Otomatis (default perangkat)</option>` +
    list.map((v,i)=>`<option value="${v.name}">${v.name} (${v.lang})${v.default?' · default':''}</option>`).join('');
}
if ('speechSynthesis' in window) {
  loadVoices();
  window.speechSynthesis.onvoiceschanged = loadVoices;
}

// ---------- Translation ----------
async function translateText(text, from, to){
  const clean = (text||'').trim();
  if (!clean) return '';
  if (from === to) return clean;
  // 1) Google GTX endpoint (gratis, tanpa key)
  try {
    const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=${encodeURIComponent(from)}&tl=${encodeURIComponent(to)}&dt=t&q=${encodeURIComponent(clean)}`;
    const res = await fetch(url);
    if (res.ok) {
      const data = await res.json();
      const out = (data[0]||[]).map(x=>x[0]).join('');
      if (out) return out;
    }
  } catch(e){ /* lanjut ke fallback */ }
  // 2) MyMemory fallback
  try {
    const url = `https://api.mymemory.translated.net/get?q=${encodeURIComponent(clean)}&langpair=${encodeURIComponent(from)}|${encodeURIComponent(to)}`;
    const res = await fetch(url);
    const data = await res.json();
    const out = data?.responseData?.translatedText;
    if (out && !/INVALID|QUERY LENGTH|MYMEMORY WARNING/i.test(out)) return out;
  } catch(e){}
  throw new Error('Terjemahan gagal. Periksa koneksi internet kamu.');
}

// ---------- Speech Synthesis ----------
function speak(text, langCode){
  if (!('speechSynthesis' in window)) { toast('Perangkat tidak mendukung text-to-speech.'); return; }
  if (!text) return;
  if (els.interruptMode.checked) window.speechSynthesis.cancel();

  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = langByCode(langCode).rec;
  utter.rate = parseFloat(els.rateRange.value);
  utter.pitch = parseFloat(els.pitchRange.value);

  const chosen = els.voiceSelect.value;
  if (chosen) {
    const v = voices.find(v=>v.name===chosen);
    if (v) utter.voice = v;
  } else {
    const match = voices.find(v=>v.lang && v.lang.toLowerCase().startsWith(langCode.split('-')[0].toLowerCase()) && v.default)
      || voices.find(v=>v.lang && v.lang.toLowerCase().startsWith(langCode.split('-')[0].toLowerCase()));
    if (match) utter.voice = match;
  }

  utter.onstart = ()=>{ setBadge('speaking','🔊 Mengucapkan...'); els.liveSpeaking.hidden = false; };
  utter.onend = ()=>{ els.liveSpeaking.hidden = true; setBadge(isListening?'listening':'ready', isListening?'🎙️ Mendengarkan...':'Siap'); };
  utter.onerror = ()=>{ els.liveSpeaking.hidden = true; };

  window.speechSynthesis.speak(utter);
}
function setBadge(mode, text){
  els.liveBadge.className = 'live-badge' + (mode!=='ready' ? ' '+mode : '');
  els.liveBadgeText.textContent = text;
}

// ---------- History ----------
function renderHistory(){
  els.emptyState.style.display = history.length ? 'none' : 'block';
  els.history.querySelectorAll('.msg').forEach(n=>n.remove());
  history.forEach(item=>{
    const div = document.createElement('div');
    div.className = 'msg' + (item.loading ? ' loading' : '');
    div.innerHTML = `
      <div class="msg-top">
        <span class="msg-time">${item.time} · ${langByCode(item.from).flag} → ${langByCode(item.to).flag}</span>
        <div class="msg-actions">
          <button class="icon-btn" title="Dengarkan asli" data-act="play-orig">🔈</button>
          <button class="icon-btn" title="Dengarkan terjemahan" data-act="play-trans">🔊</button>
          <button class="icon-btn" title="Salin terjemahan" data-act="copy">📋</button>
          <button class="icon-btn" title="Hapus" data-act="del">✕</button>
        </div>
      </div>
      <div class="msg-original">${escapeHtml(item.original)}</div>
      <div class="msg-arrow">↓ ${item.loading ? 'menerjemahkan...' : 'terjemahan'} ↓</div>
      <div class="msg-translated">${escapeHtml(item.translated || '⏳ ...')}</div>
    `;
    div.querySelectorAll('.icon-btn').forEach(btn=>{
      btn.addEventListener('click', ()=>{
        const act = btn.dataset.act;
        if (act==='play-orig') speak(item.original, item.from);
        if (act==='play-trans' && item.translated && !item.loading) speak(item.translated, item.to);
        if (act==='copy' && item.translated) { navigator.clipboard.writeText(item.translated); toast('Terjemahan disalin 📋'); }
        if (act==='del') { history = history.filter(h=>h.id!==item.id); renderHistory(); }
      });
    });
    els.history.appendChild(div);
  });
  els.history.scrollTop = els.history.scrollHeight;
  const words = history.reduce((a,h)=> a + (h.original? h.original.trim().split(/\s+/).length:0), 0);
  els.statCount.textContent = `${history.length} kalimat`;
  els.statWords.textContent = `${words} kata`;
}
function escapeHtml(s){ return (s||'').replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function nowTime(){ return new Date().toLocaleTimeString('id-ID',{hour:'2-digit',minute:'2-digit',second:'2-digit'}); }

async function processUtterance(originalText, {speakIt=true}={}){
  const text = (originalText||'').trim();
  if (!text) return;
  const from = els.sourceLang.value;
  const to = els.targetLang.value;
  const item = { id: Date.now()+Math.random(), original:text, translated:'', from, to, time: nowTime(), loading:true };
  history.push(item);
  renderHistory();

  els.liveTranslated.textContent = '⏳ Menerjemahkan...';
  try {
    const translated = await translateText(text, from, to);
    item.translated = translated;
    item.loading = false;
    els.liveTranslated.textContent = translated;
    if (speakIt && els.autoSpeak.checked) speak(translated, to);
  } catch(e){
    item.translated = '⚠️ Gagal menerjemahkan (cek internet).';
    item.loading = false;
    els.liveTranslated.textContent = item.translated;
    toast('Terjemahan gagal. Periksa koneksi internet.');
  }
  renderHistory();
}

// ---------- Speech Recognition ----------
function setupRecognition(){
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) return null;
  const rec = new SR();
  rec.lang = langByCode(els.sourceLang.value).rec;
  rec.continuous = true;
  rec.interimResults = true;
  rec.maxAlternatives = 1;

  let finalBuffer = '';

  rec.onstart = ()=>{
    isListening = true;
    els.micBtn.classList.add('listening');
    els.micIcon.textContent = '⏹️';
    els.pulseRing.classList.add('active');
    els.wave.classList.add('active');
    els.liveBox.hidden = false;
    els.micStatus.textContent = '🎙️ Mendengarkan... bicara sekarang!';
    setBadge('listening','🎙️ Mendengarkan...');
  };

  rec.onend = ()=>{
    isListening = false;
    els.micBtn.classList.remove('listening');
    els.micIcon.textContent = '🎙️';
    els.pulseRing.classList.remove('active');
    els.wave.classList.remove('active');
    els.micStatus.textContent = 'Tekan tombol untuk mulai bicara';
    setBadge('ready','Siap');
    // Auto-restart untuk mode kontinu
    if (shouldKeepListening && els.continuousMode.checked) {
      clearTimeout(restartTimer);
      restartTimer = setTimeout(()=>{ try{ rec.start(); }catch(e){} }, 350);
    }
  };

  rec.onerror = (e)=>{
    console.warn('Recognition error:', e.error);
    if (e.error === 'not-allowed' || e.error === 'service-not-allowed') {
      shouldKeepListening = false;
      toast('Izin mic ditolak. Izinkan akses mic di browser lalu coba lagi.');
      els.micStatus.textContent = '⚠️ Izin mic ditolak — izinkan mic di browser';
    } else if (e.error === 'no-speech') {
      // diam sesaat, biarkan auto-restart
    } else if (e.error === 'network') {
      toast('Jaringan bermasalah untuk pengenalan suara. Coba lagi.');
    }
  };

  rec.onresult = (event)=>{
    let interim = '';
    let finalText = '';
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const alt = event.results[i][0].transcript;
      if (event.results[i].isFinal) finalText += alt;
      else interim += alt;
    }

    if (finalText.trim()) {
      finalBuffer += finalText.trim() + ' ';
      els.liveOriginal.textContent = finalBuffer.trim();
      // Proses kalimat final
      const toProcess = finalText.trim();
      finalBuffer = '';
      processUtterance(toProcess);
      // Terjemahan interim untuk preview cepat
      clearTimeout(interimTimer);
    } else if (interim.trim()) {
      els.liveOriginal.textContent = interim.trim();
      // Preview terjemahan interim (debounce 700ms)
      clearTimeout(interimTimer);
      const seq = ++translateSeq;
      interimTimer = setTimeout(async ()=>{
        if (seq !== translateSeq) return;
        try {
          const t = await translateText(interim.trim(), els.sourceLang.value, els.targetLang.value);
          if (seq === translateSeq) els.liveTranslated.textContent = t;
        } catch(e){}
      }, 700);
    }
  };

  return rec;
}
recognition = setupRecognition();

function toggleMic(){
  if (!hasRecognition) {
    toast('Browser ini tidak mendukung mic. Gunakan Chrome/Edge, atau coba Mode Demo di bawah.');
    return;
  }
  if (!recognition) recognition = setupRecognition();
  if (isListening) {
    shouldKeepListening = false;
    try{ recognition.stop(); }catch(e){}
  } else {
    shouldKeepListening = true;
    recognition.lang = langByCode(els.sourceLang.value).rec;
    try{ recognition.start(); }catch(e){ toast('Mic sedang digunakan aplikasi lain.'); }
  }
}
els.micBtn.addEventListener('click', toggleMic);
document.addEventListener('keydown', (e)=>{
  if (e.code === 'Space' && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) {
    e.preventDefault(); toggleMic();
  }
});

// ---------- Controls ----------
els.stopSpeakBtn.addEventListener('click', ()=>{ window.speechSynthesis?.cancel(); els.liveSpeaking.hidden = true; toast('Suara berhenti ⏹️'); });
els.clearBtn.addEventListener('click', ()=>{ history = []; renderHistory(); els.liveOriginal.textContent='...'; els.liveTranslated.textContent='...'; toast('Riwayat dihapus 🗑️'); });
els.downloadBtn.addEventListener('click', ()=>{
  if (!history.length) { toast('Belum ada riwayat untuk diunduh.'); return; }
  const lines = history.map(h=>`[${h.time}] ${langByCode(h.from).name}: ${h.original}\n[${langByCode(h.to).name}]: ${h.translated}\n`).join('\n');
  const blob = new Blob([`BicaraKu — Transkrip Percakapan\n${new Date().toLocaleString('id-ID')}\n${'='.repeat(50)}\n\n${lines}`], {type:'text/plain;charset=utf-8'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'bicaraku-transkrip.txt';
  a.click();
  URL.revokeObjectURL(a.href);
  toast('Transkrip diunduh ⬇️');
});
els.rateRange.addEventListener('input', ()=> els.rateVal.textContent = parseFloat(els.rateRange.value).toFixed(1)+'x');
els.pitchRange.addEventListener('input', ()=> els.pitchVal.textContent = parseFloat(els.pitchRange.value).toFixed(1));
els.testVoiceBtn.addEventListener('click', ()=>{
  const to = els.targetLang.value;
  const sample = to.startsWith('en') ? 'Hello! Nice to meet you. I am your real-time translator.'
    : to==='id' ? 'Halo! Senang bertemu dengan Anda. Saya penerjemah real-time Anda.'
    : `Halo! Ini adalah tes suara dalam bahasa ${langByCode(to).name}.`;
  speak(sample, to);
});

// ---------- Demo phrases ----------
DEMO_PHRASES.forEach(phrase=>{
  const b = document.createElement('button');
  b.className = 'demo-item';
  b.textContent = `“${phrase}”`;
  b.addEventListener('click', ()=>{
    els.liveBox.hidden = false;
    els.liveOriginal.textContent = phrase;
    processUtterance(phrase);
    toast('Menerjemahkan contoh kalimat...');
  });
  els.demoList.appendChild(b);
});

renderHistory();
