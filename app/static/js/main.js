/* =============================================================
   EMMA-Lite — frontend controller
   Handles chat, voice recording (MediaRecorder), state UI, and TTS playback.
   ============================================================= */

const els = {
  chat: document.getElementById("chat"),
  input: document.getElementById("text-input"),
  sendBtn: document.getElementById("send-btn"),
  micBtn: document.getElementById("mic-btn"),
  typing: document.getElementById("typing-indicator"),
  waveform: document.getElementById("waveform"),
  audio: document.getElementById("response-audio"),
  history: document.getElementById("history-list"),
  resetBtn: document.getElementById("reset-btn"),
  retrievalList: document.getElementById("retrieval-list"),
  chipIntent: document.getElementById("chip-intent"),
  chipLatency: document.getElementById("chip-latency"),
  emergency: document.getElementById("emergency-banner"),
  dismissEmergency: document.getElementById("dismiss-emergency"),
  welcome: document.getElementById("welcome-card"),
  status: {
    llm: { dot: document.getElementById("status-llm"), val: document.getElementById("status-llm-val") },
    stt: { dot: document.getElementById("status-stt"), val: document.getElementById("status-stt-val") },
    tts: { dot: document.getElementById("status-tts"), val: document.getElementById("status-tts-val") },
    rag: { dot: document.getElementById("status-rag"), val: document.getElementById("status-rag-val") },
  },
};

let mediaRecorder = null;
let recordedChunks = [];
let isRecording = false;
let isBusy = false;

/* -------------------------------------------- UI helpers */

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function appendBubble(role, text, opts = {}) {
  if (els.welcome) els.welcome.classList.add("hidden");
  const div = document.createElement("div");
  div.className = `bubble ${role}` + (opts.emergency ? " emergency" : "");
  let meta = "";
  if (opts.intent || opts.latency != null) {
    const parts = [];
    if (opts.intent) parts.push(`<span class="bubble__badge">intent: ${escapeHtml(opts.intent)}</span>`);
    if (opts.latency != null) parts.push(`<span class="bubble__badge">${opts.latency} ms</span>`);
    meta = `<div class="bubble__meta">${parts.join("")}</div>`;
  }
  div.innerHTML = `<div>${escapeHtml(text)}</div>${meta}`;
  els.chat.appendChild(div);
  div.scrollIntoView({ behavior: "smooth", block: "end" });
  return div;
}

function appendHistory(role, text) {
  const empty = els.history.querySelector(".history-list__empty");
  if (empty) empty.remove();
  const li = document.createElement("li");
  li.className = role;
  li.textContent = text.length > 60 ? text.slice(0, 60) + "…" : text;
  els.history.appendChild(li);
  els.history.scrollTop = els.history.scrollHeight;
}

function showTyping(show) {
  els.typing.classList.toggle("hidden", !show);
}

function setBusy(busy) {
  isBusy = busy;
  els.sendBtn.disabled = busy;
  els.input.disabled = busy;
  els.micBtn.disabled = busy && !isRecording;
}

function renderRetrieval(sources) {
  if (!sources || sources.length === 0) {
    els.retrievalList.innerHTML = `<div class="retrieval__empty">No retrievals for this turn.</div>`;
    return;
  }
  els.retrievalList.innerHTML = sources.map((s, i) => `
    <div class="source-card">
      <div class="source-card__head">
        <div>Source ${i + 1} · ${escapeHtml(s.source)}</div>
        <div class="source-card__score">score ${s.score}</div>
      </div>
      <div class="source-card__body">${escapeHtml(s.text).slice(0, 600)}</div>
    </div>
  `).join("");
}

function updateChips(intent, latency) {
  if (intent) {
    els.chipIntent.textContent = `intent: ${intent.intent}`;
    els.chipIntent.style.color = intent.is_emergency ? "#dc2626" : "";
  }
  if (latency != null) els.chipLatency.textContent = `latency: ${latency} ms`;
}

function flashEmergency(on) {
  els.emergency.classList.toggle("hidden", !on);
}

function playTTS(url) {
  if (!url) return;
  try {
    els.audio.src = url;
    const p = els.audio.play();
    if (p && typeof p.catch === "function") p.catch(() => { /* autoplay blocked */ });
  } catch (_) { /* noop */ }
}

/* -------------------------------------------- API calls */

async function sendText(message) {
  if (!message || !message.trim() || isBusy) return;
  appendBubble("user", message);
  appendHistory("user", message);
  els.input.value = "";
  setBusy(true);
  showTyping(true);

  try {
    const resp = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.error || "Request failed");
    handleAssistant(data);
  } catch (err) {
    appendBubble("assistant", `Sorry — something went wrong. (${err.message})`);
  } finally {
    showTyping(false);
    setBusy(false);
  }
}

async function sendAudio(blob) {
  setBusy(true);
  showTyping(true);
  const fd = new FormData();
  fd.append("audio", blob, "speech.webm");
  try {
    const resp = await fetch("/api/voice", { method: "POST", body: fd });
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.error || "Voice request failed");
    if (data.transcript) {
      appendBubble("user", data.transcript);
      appendHistory("user", data.transcript);
    }
    handleAssistant(data);
  } catch (err) {
    appendBubble("assistant", `I couldn't transcribe that. (${err.message})`);
  } finally {
    showTyping(false);
    setBusy(false);
  }
}

function handleAssistant(data) {
  const isEmerg = data.intent && data.intent.is_emergency;
  appendBubble("assistant", data.reply, {
    intent: data.intent && data.intent.intent,
    latency: data.latency_ms,
    emergency: isEmerg,
  });
  appendHistory("assistant", data.reply);
  renderRetrieval(data.sources);
  updateChips(data.intent, data.latency_ms);
  flashEmergency(!!isEmerg);
  playTTS(data.audio_url);
}

/* -------------------------------------------- Voice recording */

async function toggleRecording() {
  if (isBusy && !isRecording) return;
  if (isRecording) {
    stopRecording();
    return;
  }

  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const mime = pickMime();
    mediaRecorder = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
    recordedChunks = [];
    mediaRecorder.ondataavailable = (e) => {
      if (e.data && e.data.size > 0) recordedChunks.push(e.data);
    };
    mediaRecorder.onstop = () => {
      const type = mediaRecorder.mimeType || "audio/webm";
      const blob = new Blob(recordedChunks, { type });
      stream.getTracks().forEach((t) => t.stop());
      sendAudio(blob);
    };
    mediaRecorder.start();
    isRecording = true;
    els.micBtn.classList.add("recording");
    els.waveform.classList.add("active");
  } catch (err) {
    appendBubble("assistant", `Microphone access was blocked. (${err.message})`);
  }
}

function stopRecording() {
  if (mediaRecorder && mediaRecorder.state !== "inactive") {
    mediaRecorder.stop();
  }
  isRecording = false;
  els.micBtn.classList.remove("recording");
  els.waveform.classList.remove("active");
}

function pickMime() {
  const candidates = [
    "audio/webm;codecs=opus",
    "audio/webm",
    "audio/ogg;codecs=opus",
    "audio/mp4",
  ];
  for (const m of candidates) {
    if (window.MediaRecorder && MediaRecorder.isTypeSupported(m)) return m;
  }
  return "";
}

/* -------------------------------------------- Status poll */

async function refreshStatus() {
  try {
    const resp = await fetch("/api/status");
    const data = await resp.json();
    setStatus("llm", data.llm);
    setStatus("stt", data.stt);
    setStatus("tts", data.tts);
    setStatus("rag", data.rag);
  } catch (_) {
    Object.keys(els.status).forEach((k) => setStatus(k, "error"));
  }
}

function setStatus(name, value) {
  const node = els.status[name];
  if (!node) return;
  node.val.textContent = value;
  node.dot.classList.remove("ok", "warn", "error");
  if (value === "ready" || value === "online") node.dot.classList.add("ok");
  else if (value === "fallback" || value === "loading") node.dot.classList.add("warn");
  else node.dot.classList.add("error");
}

/* -------------------------------------------- Wire up */

els.sendBtn.addEventListener("click", () => sendText(els.input.value));
els.input.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    sendText(els.input.value);
  }
});
els.micBtn.addEventListener("click", toggleRecording);

els.resetBtn.addEventListener("click", async () => {
  await fetch("/api/reset", { method: "POST" });
  els.chat.innerHTML = "";
  els.history.innerHTML = `<li class="history-list__empty">No turns yet.</li>`;
  els.retrievalList.innerHTML = `<div class="retrieval__empty">No retrievals yet.</div>`;
  els.chipIntent.textContent = "intent: —";
  els.chipLatency.textContent = "latency: —";
  flashEmergency(false);
  if (els.welcome) els.welcome.classList.remove("hidden");
});

els.dismissEmergency.addEventListener("click", () => flashEmergency(false));

document.querySelectorAll(".quick-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    const prompt = btn.dataset.prompt;
    if (prompt) sendText(prompt);
  });
});

refreshStatus();
setInterval(refreshStatus, 15000);
