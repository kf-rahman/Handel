/* pixelreel preview — client-side player */
'use strict';

// ---------------------------------------------------------------------------
// State
// ---------------------------------------------------------------------------
let meta = null;
let currentFrame = 0;
let playing = false;
let displayFps = 24;
const frameCache = new Map();      // key: t string → object URL
const prefetchQueue = new Set();   // t strings currently being fetched

let playStartWall = 0;   // performance.now() when play began
let playStartFrame = 0;  // currentFrame when play began

// ---------------------------------------------------------------------------
// DOM
// ---------------------------------------------------------------------------
const canvas     = document.getElementById('canvas');
const ctx        = canvas.getContext('2d');
const playBtn    = document.getElementById('play-btn');
const prevBtn    = document.getElementById('prev-btn');
const nextBtn    = document.getElementById('next-btn');
const scrubber   = document.getElementById('scrubber');
const timeReadout = document.getElementById('time-readout');
const fpsSelect  = document.getElementById('fps-select');
const exportBtn  = document.getElementById('export-btn');
const statusEl   = document.getElementById('status');
const sceneNameEl = document.getElementById('scene-name');

// ---------------------------------------------------------------------------
// Init
// ---------------------------------------------------------------------------
async function init() {
  await loadMeta();
  connectWS();
  await displayFrame(currentFrame);
  requestAnimationFrame(tick);
}

async function loadMeta() {
  meta = await fetch('/api/meta').then(r => r.json());
  canvas.width  = meta.w;
  canvas.height = meta.h;
  scrubber.max  = meta.total_frames - 1;
  scrubber.value = currentFrame;
  sceneNameEl.textContent = meta.name;
  updateTimeReadout();
}

// ---------------------------------------------------------------------------
// Playback loop
// ---------------------------------------------------------------------------
function tick(timestamp) {
  if (playing) {
    const elapsed = (timestamp - playStartWall) / 1000;
    const newFrame = Math.floor(playStartFrame + elapsed * meta.fps) % meta.total_frames;
    if (newFrame !== currentFrame) {
      currentFrame = newFrame;
      scrubber.value = currentFrame;
      updateTimeReadout();
      displayFrame(currentFrame);
      schedulePrefetch();
    }
  }
  requestAnimationFrame(tick);
}

function schedulePrefetch() {
  for (let i = 1; i <= 6; i++) {
    const pf = (currentFrame + i) % meta.total_frames;
    prefetchFrame(pf);
  }
}

// ---------------------------------------------------------------------------
// Frame loading
// ---------------------------------------------------------------------------
function frameKey(frameIdx) {
  return (frameIdx / meta.fps).toFixed(5);
}

async function displayFrame(frameIdx) {
  const key = frameKey(frameIdx);
  let url = frameCache.get(key);
  if (!url) {
    url = await fetchFrame(frameIdx);
  }
  const img = new Image();
  img.onload = () => ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
  img.src = url;
}

async function fetchFrame(frameIdx) {
  const t = frameIdx / meta.fps;
  const key = t.toFixed(5);
  if (frameCache.has(key)) return frameCache.get(key);

  const resp = await fetch(`/api/frame?t=${t}`);
  const blob = await resp.blob();
  const url = URL.createObjectURL(blob);
  frameCache.set(key, url);
  prefetchQueue.delete(key);
  return url;
}

function prefetchFrame(frameIdx) {
  const key = frameKey(frameIdx);
  if (frameCache.has(key) || prefetchQueue.has(key)) return;
  prefetchQueue.add(key);
  fetchFrame(frameIdx).catch(() => prefetchQueue.delete(key));
}

// ---------------------------------------------------------------------------
// Controls
// ---------------------------------------------------------------------------
function togglePlay() {
  playing = !playing;
  if (playing) {
    playStartWall  = performance.now();
    playStartFrame = currentFrame;
    playBtn.textContent = '⏸';
  } else {
    playBtn.textContent = '▶';
  }
}

function stepFrame(delta) {
  if (playing) togglePlay();
  currentFrame = Math.max(0, Math.min(meta.total_frames - 1, currentFrame + delta));
  scrubber.value = currentFrame;
  updateTimeReadout();
  displayFrame(currentFrame);
}

function updateTimeReadout() {
  if (!meta) return;
  const t = (currentFrame / meta.fps).toFixed(2);
  timeReadout.textContent = `${t}s · frame ${currentFrame}/${meta.total_frames - 1}`;
}

// ---------------------------------------------------------------------------
// WebSocket
// ---------------------------------------------------------------------------
function connectWS() {
  const ws = new WebSocket(`ws://${location.host}/ws`);

  ws.onmessage = async (e) => {
    let msg;
    try { msg = JSON.parse(e.data); } catch { return; }
    if (msg.type === 'reload') {
      setStatus('reloaded');
      // Revoke old object URLs to free memory
      for (const url of frameCache.values()) URL.revokeObjectURL(url);
      frameCache.clear();
      prefetchQueue.clear();
      await loadMeta();
      // Clamp to new duration
      currentFrame = Math.min(currentFrame, meta.total_frames - 1);
      scrubber.value = currentFrame;
      await displayFrame(currentFrame);
      setTimeout(() => setStatus(''), 1500);
    }
  };

  ws.onclose = () => setTimeout(connectWS, 1000);
}

// ---------------------------------------------------------------------------
// Export
// ---------------------------------------------------------------------------
async function triggerExport() {
  setStatus('exporting…');
  exportBtn.disabled = true;
  try {
    const resp = await fetch('/api/export', { method: 'POST' });
    const data = await resp.json();
    setStatus(`→ ${data.out}`);
  } catch {
    setStatus('export failed');
  } finally {
    exportBtn.disabled = false;
  }
}

function setStatus(msg) {
  statusEl.textContent = msg;
}

// ---------------------------------------------------------------------------
// Event wiring
// ---------------------------------------------------------------------------
playBtn.addEventListener('click', togglePlay);
prevBtn.addEventListener('click', () => stepFrame(-1));
nextBtn.addEventListener('click', () => stepFrame(1));
exportBtn.addEventListener('click', triggerExport);

scrubber.addEventListener('input', () => {
  if (playing) togglePlay();
  currentFrame = parseInt(scrubber.value, 10);
  updateTimeReadout();
  displayFrame(currentFrame);
});

fpsSelect.addEventListener('change', () => {
  displayFps = parseInt(fpsSelect.value, 10);
  if (playing) {
    // Re-anchor so speed change takes effect immediately
    playStartWall  = performance.now();
    playStartFrame = currentFrame;
  }
});

document.addEventListener('keydown', (e) => {
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') return;
  if (e.code === 'Space') { e.preventDefault(); togglePlay(); }
  if (e.code === 'ArrowLeft')  { e.preventDefault(); stepFrame(-1); }
  if (e.code === 'ArrowRight') { e.preventDefault(); stepFrame(1); }
  if (e.code === 'KeyE')       { e.preventDefault(); triggerExport(); }
});

// ---------------------------------------------------------------------------
// Boot
// ---------------------------------------------------------------------------
init();
