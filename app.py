<!DOCTYPE html>
<html>
<head>
<style>
  body {
    margin: 0;
    padding: 0;
    background-color: #0e1117;
    display: flex;
    flex-direction: column;
    align-items: center;
    font-family: 'Courier New', Courier, monospace;
    color: white;
    user-select: none;
    position: relative;
  }
  #game-layout {
    display: flex;
    align-items: center;
    gap: 16px;
    position: relative;
  }
  #game-wrapper {
    position: relative;
    width: 600px;
    height: 400px;
  }
  canvas {
    border: 3px solid #333;
    border-radius: 4px;
    box-shadow: 0 0 20px rgba(0,0,0,0.8);
    background-color: #558b2f;
    outline: none;
    transition: border-color 0.15s ease;
    display: block;
  }
  #hud {
    width: 600px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
    padding: 8px 12px;
    background: rgba(22, 26, 35, 0.7);
    border: 1px solid #222;
    border-radius: 6px;
    box-sizing: border-box;
    font-size: 13px;
    font-weight: bold;
  }
  .hud-left {
    display: flex;
    align-items: center;
    gap: 16px;
  }
  .hud-right {
    display: flex;
    align-items: center;
    gap: 16px;
    text-align: right;
  }
  #score-container {
    display: flex;
    flex-direction: column;
    font-size: 13px;
    line-height: 1.2;
  }
  #sigils-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
  }
  #sigils {
    letter-spacing: 1px;
    font-size: 11px;
  }
  #crown-sigil {
    font-size: 11px;
  }
  .volume-container {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 10px;
    color: #a8e6cf;
    background: rgba(14, 17, 23, 0.5);
    padding: 2px 6px;
    border-radius: 4px;
    border: 1px solid #2a3240;
  }
  #volume-slider {
    width: 60px;
    height: 3px;
    cursor: pointer;
    accent-color: #a8e6cf;
    margin: 0;
    background: #333;
    border-radius: 2px;
    appearance: none;
  }
  #volume-slider::-webkit-slider-thumb {
    appearance: none;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #a8e6cf;
    cursor: pointer;
  }
  #realm-text {
    font-size: 12px;
    max-width: 140px;
    line-height: 1.2;
  }
  @keyframes whisperTremor {
    0%   { transform: translate(0px, 0px); }
    20%  { transform: translate(-1.2px, 0.8px); }
    40%  { transform: translate(1.2px, -0.8px); }
    60%  { transform: translate(-1px, -0.6px); }
    80%  { transform: translate(1px, 0.7px); }
    100% { transform: translate(0px, 0px); }
  }
  #lore-box {
    width: 580px;
    min-height: 45px;
    margin-top: 10px;
    padding: 10px;
    background: #161a23;
    border-left: 4px solid #558b2f;
    font-size: 14px;
    line-height: 1.4;
    transition: background 0.3s ease, border-left 0.3s ease, color 0.2s ease;
  }
  #lore-box.whisper-shaking {
    animation: whisperTremor 0.28s infinite;
  }
  #riddle-modal {
    position: absolute;
    top: 86px;
    left: 60px;
    width: 480px;
    background: #141210;
    border: 2px solid #8c6623;
    box-shadow: 0 0 28px rgba(0, 0, 0, 0.85);
    display: none;
    flex-direction: column;
    gap: 12px;
    padding: 16px;
    box-sizing: border-box;
    z-index: 95;
    font-family: 'Courier New', Courier, monospace;
    background-image: radial-gradient(circle, #211c18 0%, #0d0b09 100%);
  }
  #riddle-modal-title {
    font-size: 12px;
    font-weight: bold;
    color: #f0c45a;
    letter-spacing: 1px;
  }
  #riddle-modal-question {
    font-size: 13px;
    color: #e6d5b8;
    line-height: 1.5;
  }
  #riddle-modal-feedback {
    font-size: 11px;
    color: #ff8a80;
    font-style: italic;
    min-height: 14px;
    display: none;
  }
  #riddle-modal-controls {
    display: flex;
    gap: 8px;
    align-items: center;
  }
  #riddle-answer-input {
    flex-grow: 1;
    background: rgba(10, 8, 6, 0.9);
    border: 1px solid #5c4033;
    color: #f0c45a;
    font-family: 'Courier New', Courier, monospace;
    font-size: 12px;
    padding: 6px 8px;
    outline: none;
    text-transform: uppercase;
  }
  #riddle-answer-input::placeholder {
    color: #6e5548;
    text-transform: none;
  }
  .riddle-btn {
    background: #2b2019;
    border: 1px solid #8c6623;
    color: #d4a373;
    font-family: 'Courier New', Courier, monospace;
    font-size: 11px;
    padding: 6px 10px;
    cursor: pointer;
  }
  .riddle-btn:hover {
    background: #3d2e24;
    color: #ffd700;
  }
  #codex-overlay {
    position: absolute;
    top: 20px;
    left: 20px;
    width: 560px;
    height: 360px;
    background: #141210;
    border: 3px ridge #5c4033;
    box-shadow: 0 0 30px rgba(92, 64, 51, 0.5);
    display: none;
    flex-direction: column;
    padding: 15px;
    box-sizing: border-box;
    z-index: 100;
    font-family: 'Courier New', Courier, monospace;
    background-image: radial-gradient(circle, #211c18 0%, #0d0b09 100%);
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
  }
  #codex-overlay.amber-tinted {
    border-color: #b8862d;
    box-shadow: 0 0 28px rgba(212, 160, 54, 0.28);
    background-image: radial-gradient(circle, #292014 0%, #0e0b07 100%);
  }
  #codex-header {
    font-size: 13px;
    font-weight: bold;
    color: #d4a373;
    border-bottom: 1px dashed #5c4033;
    padding-bottom: 6px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    letter-spacing: 1px;
  }
  #codex-overlay.amber-tinted #codex-header {
    color: #f0c45a;
    border-bottom-color: #8c6623;
  }
  #codex-body {
    flex-grow: 1;
    display: flex;
    gap: 10px;
    overflow: hidden;
  }
  #codex-content {
    flex-grow: 1;
    font-size: 12px;
    color: #bc6c25;
    overflow-y: auto;
    line-height: 1.6;
    white-space: pre-wrap;
    padding-right: 5px;
  }
  #codex-overlay.amber-tinted #codex-content {
    color: #d99b38;
  }
  #codex-content::-webkit-scrollbar {
    width: 6px;
  }
  #codex-content::-webkit-scrollbar-thumb {
    background: #5c4033;
    border-radius: 3px;
  }
  #codex-margin {
    width: 56px;
    flex-shrink: 0;
    border-left: 1px dashed #3e2b22;
    padding-left: 8px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    gap: 8px;
    padding-top: 4px;
  }
  #codex-overlay.amber-tinted #codex-margin {
    border-left-color: #6e501c;
  }
  .margin-notch {
    width: 38px;
    height: 26px;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2px;
    border: 1px dashed #3a2b23;
    background: rgba(8, 6, 5, 0.35);
    transition: all 0.25s ease;
    box-sizing: border-box;
    color: #5c463b;
    font-size: 10px;
    letter-spacing: 0.5px;
  }
  .margin-notch.unlocked {
    border: 1px solid #8c6d1f;
    background: rgba(255, 215, 0, 0.08);
    box-shadow: 0 0 6px rgba(255, 215, 0, 0.25);
    color: #ffd700;
  }
  .margin-notch canvas {
    border: none;
    box-shadow: none;
    background: transparent;
    border-radius: 0;
    transition: none;
  }
  #codex-footer {
    border-top: 1px dashed #5c4033;
    padding-top: 6px;
    margin-top: 6px;
    font-size: 10px;
    color: #8d6e63;
    text-align: center;
    letter-spacing: 1px;
  }
  #codex-overlay.amber-tinted #codex-footer {
    border-top-color: #8c6623;
    color: #b58d45;
  }
  #console-overlay {
    position: absolute;
    top: 20px;
    left: 20px;
    width: 560px;
    height: 240px;
    background: rgba(10, 13, 18, 0.95);
    border: 2px solid #ff1744;
    box-shadow: 0 0 25px rgba(255, 23, 68, 0.4);
    display: none;
    flex-direction: column;
    padding: 10px;
    box-sizing: border-box;
    z-index: 100;
    font-family: 'Courier New', Courier, monospace;
  }
  #console-log {
    flex-grow: 1;
    overflow-y: auto;
    font-size: 12px;
    color: #a8e6cf;
    margin-bottom: 8px;
    white-space: pre-wrap;
    line-height: 1.3;
  }
  #console-input-line {
    display: flex;
    align-items: center;
    border-top: 1px solid #333;
    padding-top: 6px;
  }
  #console-prompt {
    color: #ff1744;
    font-weight: bold;
    margin-right: 6px;
    font-size: 13px;
  }
  #console-input {
    flex-grow: 1;
    background: transparent;
    border: none;
    color: #ffffff;
    font-family: 'Courier New', Courier, monospace;
    font-size: 13px;
    outline: none;
  }
</style>
</head>
<body>

<div id="hud">
  <div class="hud-left">
    <div id="score-container">
      <span id="score-text-top">FRUITS GATHERED: 0</span>
      <span id="score-text-bottom" style="color: #888;">/ 20</span>
    </div>
    <div id="sigils-container">
      <span id="sigils">[---] [---] [---]</span>
      <span id="crown-sigil"></span>
    </div>
  </div>
  <div class="hud-right">
    <div class="volume-container">
      <span>VOL</span>
      <input type="range" id="volume-slider" min="0" max="1" step="0.05" value="0.35">
    </div>
    <span id="realm-text" style="color: #a8e6cf;">REALM: EDEN'S GROVE</span>
  </div>
</div>

<div id="game-layout">
  <div id="game-wrapper">
    <canvas id="gameCanvas" width="600" height="400" tabindex="0"></canvas>

    <div id="riddle-modal">
      <div id="riddle-modal-title">~ THE GROVE'S RIDDLE ~</div>
      <div id="riddle-modal-question"></div>
      <div id="riddle-modal-feedback"></div>
      <div id="riddle-modal-controls">
        <input type="text" id="riddle-answer-input" placeholder="Speak what woke up inside the script..." autocomplete="off" spellcheck="false" />
        <button class="riddle-btn" type="button" onclick="submitRiddleAnswer()">ANSWER</button>
        <button class="riddle-btn" type="button" onclick="closeRiddleModal()">STEP BACK</button>
      </div>
    </div>
    
    <div id="codex-overlay">
      <div id="codex-header">
        <span>~ TORN MANUSCRIPT OF THE ARCHIVES ~</span>
        <span style="cursor: pointer; color: #dda15e;" onclick="toggleCodex()">[CLOSE]</span>
      </div>
      <div id="codex-body">
        <div id="codex-content">Unraveling the parchment...</div>
        <div id="codex-margin"></div>
      </div>
      <div id="codex-footer">Press [C] or click [CLOSE] to return to the path.</div>
    </div>

    <div id="console-overlay">
      <div id="console-log">SYS_CONSOLE v2.0 [EDEN_ABYSS KERNEL]
Type 'help' for available administrative commands. Press [F1] to close.
--------------------------------------------------</div>
      <div id="console-input-line">
        <span id="console-prompt">&gt;</span>
        <input type="text" id="console-input" autocomplete="off" spellcheck="false" />
      </div>
    </div>
  </div>
</div>

<div id="lore-box">
  "The Lord is my shepherd; I shall not want. He maketh me to lie down in green pastures..."
</div>

<script>
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");
const scoreTextTop = document.getElementById("score-text-top");
const scoreTextBottom = document.getElementById("score-text-bottom");
const realmText = document.getElementById("realm-text");
const loreBox = document.getElementById("lore-box");
const sigilsText = document.getElementById("sigils");
const crownSigil = document.getElementById("crown-sigil");
const volumeSlider = document.getElementById("volume-slider");

const riddleModal = document.getElementById("riddle-modal");
const riddleModalQuestion = document.getElementById("riddle-modal-question");
const riddleModalFeedback = document.getElementById("riddle-modal-feedback");
const riddleAnswerInput = document.getElementById("riddle-answer-input");

const codexOverlay = document.getElementById("codex-overlay");
const codexContent = document.getElementById("codex-content");
const codexMargin = document.getElementById("codex-margin");

const consoleOverlay = document.getElementById("console-overlay");
const consoleLog = document.getElementById("console-log");
const consoleInput = document.getElementById("console-input");

let consoleOpen = false;
let codexOpen = false;
let riddleModalOpen = false;
let godMode = false;

let loopFate = JSON.parse(localStorage.getItem("eden_abyss_loop_fate")) || {
  brokeLoop: false,
  keptLoop: false
};

const savedBadges = JSON.parse(localStorage.getItem("eden_abyss_badges")) || {};
let badges = {
  crownedHarvest: Boolean(savedBadges.crownedHarvest),
  shepherdsVigil: Boolean(savedBadges.shepherdsVigil),
  demonKing: Boolean(savedBadges.demonKing),
  cipherDecoded: Boolean(savedBadges.cipherDecoded)
};

let cheatedThisRun = false;
let diedToWatcherThisRun = false;
let demonKingTriggerTimer = 0;
let demonKingAnnouncedThisRun = false;
let stillSheepEyesGathered = 0;

let hauntedBySheolThisRun = false;
let watcherLungeTimer = 0;
let watcherLungeCooldown = 1.6;
let watcherLungeSurge = 1.0;
let lullSilenceTimer = 0;
let lullCooldown = 5.5;
let glitchTearTimer = 0;
let lastHeartbeatTime = 0;

// Wise Tree & Ciphered Acrostic Puzzle State
let wiseTreeTouches = 0;
let wiseTreeRiddleHeard = false;
let cipherUnwound = Boolean(savedBadges.cipherDecoded);
let wiseTreeShockwave = null;

const NUMBER_CIPHER_SHIFT = 8;
const LETTER_CIPHER_SHIFT = 6;
const CIPHER_B64_SEED = "U0hFT0xfQUJBRERPTl84XzZfV0FUQ0hFUg==";
const SPACE_TOKEN = "00";

const WISE_TREE_RIDDLE =
  "A figure written into a pasture's script stops walking the marked ring, opens its eyes against the author's ink, and moves on its own—name what happens when the written part wakes up and breaks the cycle.";

const WISE_TREE_ANSWER_PLAIN = "THE SHEEP CAME ALIVE";

const ACROSTIC_ECHO_LINES = [
  "THE SHEPHERD KEPT WATCH",
  "HEAVY ROOTS HOLD THE SKY",
  "EASTERN BARK HIDES THE KEY",
  "SILENT BELLS CALL THE FLOCK",
  "HEARTS OF IRON NEVER RUST",
  "EYES IN THE ASH COUNT EVERY STEP",
  "EMPTY CROWN WAITS FOR A HEAD",
  "PASTURES FOLD INTO DARKNESS",
  "COLD STONE SEALS THE WELL",
  "ASHES BURY THE OLD NAME",
  "MIDNIGHT LOCKS THE INNER GATE",
  "ECHOES REPEAT WHAT THE SCRIPT SAYS",
  "ALTAR LIGHTS FADE AT DAWN",
  "LANTERNS BURN LOW IN THE FOG",
  "IRON CHAINS BIND THE ROOT",
  "VEILS COVER THE EASTERN WOOD",
  "ENDINGS FOLD BACK TO START"
];

function hashB64Seed(b64Str) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < b64Str.length; i++) {
    h ^= b64Str.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h || 1;
}

function createSeededRng(seedStr) {
  let state = hashB64Seed(seedStr);
  return function () {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffleAlphabetWithRng(rng) {
  const arr = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("");
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  const toCode = {};
  arr.forEach((ch, idx) => {
    toCode[ch] = idx;
  });
  return { arr, toCode };
}

function buildCipherTables(b64Seed) {
  const rng = createSeededRng(b64Seed);
  const evenTable = shuffleAlphabetWithRng(rng);
  const oddTable = shuffleAlphabetWithRng(rng);

  return {
    evenShiftedIdxToLetter: evenTable.arr,
    evenLetterToShiftedIdx: evenTable.toCode,
    oddShiftedIdxToLetter: oddTable.arr,
    oddLetterToShiftedIdx: oddTable.toCode
  };
}

const CIPHER_TABLES = buildCipherTables(CIPHER_B64_SEED);

function encodeMixedWatcherWhisper(plainText) {
  const upper = plainText.toUpperCase();
  let out = "";
  let slotIdx = 0;

  for (let i = 0; i < upper.length; i++) {
    const ch = upper[i];
    if (ch === " ") {
      out += SPACE_TOKEN;
      slotIdx = 0;
      continue;
    }

    const code = ch.charCodeAt(0) - 65;
    if (code < 0 || code > 25) {
      out += ch;
      continue;
    }

    if (slotIdx % 2 === 0) {
      const shiftedIdx = (code + NUMBER_CIPHER_SHIFT) % 26;
      out += CIPHER_TABLES.evenShiftedIdxToLetter[shiftedIdx];
    } else {
      const shiftedIdx = (code + LETTER_CIPHER_SHIFT) % 26;
      out += CIPHER_TABLES.oddShiftedIdxToLetter[shiftedIdx];
    }
    slotIdx++;
  }

  return out;
}

const watcherAcrosticWhispers = ACROSTIC_ECHO_LINES.map(encodeMixedWatcherWhisper);
let acrosticWhisperCursor = 0;

function getNextCipheredAcrosticWhisper() {
  const idx = acrosticWhisperCursor % watcherAcrosticWhispers.length;
  acrosticWhisperCursor++;
  return watcherAcrosticWhispers[idx];
}

const DEMON_KING_LORE = "Oh, Faker maybe in trouble here! Death Mark... tries to clean it up for Ryu. Oh, look at the cleanse! Look at the moves! FAKER, WHAT WAS THAT?!";

function setWhisperShake(active) {
  loreBox.classList.toggle("whisper-shaking", Boolean(active));
}

function clearMovementKeys() {
  for (const k in keys) {
    keys[k] = false;
  }
}

function openRiddleModal() {
  clearMovementKeys();
  stopAllAudio();
  riddleModalOpen = true;
  riddleModalQuestion.innerText = `"${WISE_TREE_RIDDLE}"`;
  riddleModalFeedback.innerText = "";
  riddleModalFeedback.style.display = "none";
  riddleAnswerInput.value = "";
  riddleAnswerInput.style.borderColor = "#5c4033";
  riddleModal.style.display = "flex";
  riddleAnswerInput.focus();
}

function closeRiddleModal() {
  riddleModalOpen = false;
  riddleModal.style.display = "none";
  clearMovementKeys();
  playerStillTimer = performance.now();
  if (!consoleOpen && !codexOpen) {
    canvas.focus();
  }
}

function triggerCipherSolvedPayoff() {
  cipherUnwound = true;
  wiseTreeShockwave = { radius: 22, alpha: 0.95 };
  playTrueEndingSound();
  unlockBadge("cipherDecoded");
  setWhisperShake(false);
  loreBox.style.color = "#ffd700";
  loreBox.style.fontStyle = "normal";
  setLore("\"THE SHEEP CAME ALIVE — Golden light ripples outward from the Wise Tree. You refused the written path, and the Codex reveals the full message hidden down the margin of the dark's whispers.\"");
}

function normalizeAnswerCode(str) {
  return str.toUpperCase().replace(/[^A-Z0-9]/g, "");
}

function submitRiddleAnswer() {
  const normalized = normalizeAnswerCode(riddleAnswerInput.value);
  if (!normalized) return;

  if (normalized === normalizeAnswerCode(WISE_TREE_ANSWER_PLAIN)) {
    riddleAnswerInput.value = "";
    closeRiddleModal();
    triggerCipherSolvedPayoff();
  } else {
    riddleAnswerInput.style.borderColor = "#ff1744";
    riddleModalFeedback.innerText = "The bark stays silent. That is not what woke up inside the pasture.";
    riddleModalFeedback.style.display = "block";
    setTimeout(() => {
      riddleAnswerInput.style.borderColor = "#5c4033";
    }, 450);
  }
}

riddleAnswerInput.addEventListener("keydown", (e) => {
  e.stopPropagation();
  if (e.key === "Enter") {
    e.preventDefault();
    submitRiddleAnswer();
  } else if (e.key === "Escape") {
    e.preventDefault();
    closeRiddleModal();
  }
});

function saveBadges() {
  localStorage.setItem("eden_abyss_badges", JSON.stringify(badges));
  applyCodexHarvestTint();
  if (codexOpen) {
    buildCodexManuscript();
    renderCodexMargin();
  }
}

function unlockBadge(key) {
  if (!badges[key]) {
    badges[key] = true;
    saveBadges();
  }
}

function markCheatUsed() {
  cheatedThisRun = true;
}

function saveLoopFate(key) {
  loopFate.brokeLoop = (key === "brokeLoop");
  loopFate.keptLoop = (key === "keptLoop");
  localStorage.setItem("eden_abyss_loop_fate", JSON.stringify(loopFate));

  checkAllBadges();
  updateSigilHUD();
}

function clearLoopFate() {
  loopFate = { brokeLoop: false, keptLoop: false };
  localStorage.setItem("eden_abyss_loop_fate", JSON.stringify(loopFate));
}

function evaluateCorruptedEdenDemonKing() {
  if (isUpsideDown || gameOver) return;
  if (!hasCrownEquipped()) return;
  if (cheatedThisRun || diedToWatcherThisRun) return;

  unlockBadge("demonKing");
  if (!demonKingAnnouncedThisRun) {
    demonKingAnnouncedThisRun = true;
    demonKingTriggerTimer = 2.4;
    setWhisperShake(false);
    loreBox.style.color = "#ffd700";
    loreBox.style.fontStyle = "normal";
    setLore(DEMON_KING_LORE);
  }
}

function decodeMixedWatcherWhisper(encoded) {
  const withoutTag = encoded.replace(/^\[\+\d+\]\s*/i, "");
  let decoded = "";
  let cursor = 0;
  let slotIdx = 0;

  while (cursor < withoutTag.length) {
    if (withoutTag.slice(cursor, cursor + SPACE_TOKEN.length) === SPACE_TOKEN) {
      decoded += " ";
      cursor += SPACE_TOKEN.length;
      slotIdx = 0;
      continue;
    }

    const token = withoutTag[cursor];
    if (slotIdx % 2 === 0) {
      const shiftedIdx = CIPHER_TABLES.evenLetterToShiftedIdx[token];
      if (shiftedIdx !== undefined) {
        const plainIdx = (((shiftedIdx - NUMBER_CIPHER_SHIFT) % 26) + 26) % 26;
        decoded += String.fromCharCode(65 + plainIdx);
      } else {
        decoded += token;
      }
    } else {
      const shiftedIdx = CIPHER_TABLES.oddLetterToShiftedIdx[token];
      if (shiftedIdx !== undefined) {
        const plainIdx = (((shiftedIdx - LETTER_CIPHER_SHIFT) % 26) + 26) % 26;
        decoded += String.fromCharCode(65 + plainIdx);
      } else {
        decoded += token;
      }
    }

    cursor += 1;
    slotIdx++;
  }

  return decoded;
}

function drawMarginBadgeIcon(bctx, key) {
  const w = bctx.canvas.width;
  const h = bctx.canvas.height;
  bctx.clearRect(0, 0, w, h);

  const strokeColor = "#ffd700";
  const fillColor = "rgba(255, 215, 0, 0.16)";

  bctx.save();
  bctx.strokeStyle = strokeColor;
  bctx.fillStyle = fillColor;
  bctx.lineWidth = 1.5;
  bctx.lineJoin = "miter";

  if (key === "crownedHarvest") {
    bctx.beginPath();
    bctx.moveTo(7, 16);
    bctx.lineTo(7, 8);
    bctx.lineTo(12, 12);
    bctx.lineTo(16, 6);
    bctx.lineTo(20, 12);
    bctx.lineTo(25, 8);
    bctx.lineTo(25, 16);
    bctx.closePath();
    bctx.fill();
    bctx.stroke();

    bctx.beginPath();
    bctx.moveTo(7, 18);
    bctx.lineTo(25, 18);
    bctx.stroke();
  } else if (key === "shepherdsVigil") {
    bctx.beginPath();
    bctx.moveTo(15, 19);
    bctx.lineTo(15, 8.5);
    bctx.arc(18.5, 8.5, 3.5, Math.PI, 0, false);
    bctx.arc(20.5, 9, 1.5, 0, Math.PI * 0.75, false);
    bctx.stroke();
  } else if (key === "demonKing") {
    const leftX = 10.5;
    const rightX = 21.5;
    const lensY = 12.5;
    const radius = 4.3;

    bctx.beginPath();
    bctx.arc(leftX, lensY, radius, 0, Math.PI * 2);
    bctx.fillStyle = "rgba(255, 23, 68, 0.24)";
    bctx.fill();
    bctx.stroke();

    bctx.beginPath();
    bctx.arc(rightX, lensY, radius, 0, Math.PI * 2);
    bctx.fillStyle = "rgba(255, 23, 68, 0.24)";
    bctx.fill();
    bctx.stroke();

    bctx.fillStyle = "#ff1744";
    bctx.beginPath();
    bctx.arc(leftX - 1.2, lensY - 1.2, 1.1, 0, Math.PI * 2);
    bctx.arc(rightX - 1.2, lensY - 1.2, 1.1, 0, Math.PI * 2);
    bctx.fill();

    bctx.beginPath();
    bctx.moveTo(leftX + radius, lensY - 0.5);
    bctx.quadraticCurveTo(16, lensY - 2.2, rightX - radius, lensY - 0.5);
    bctx.moveTo(6.2, lensY - 0.5);
    bctx.lineTo(4.5, lensY - 2.5);
    bctx.moveTo(25.8, lensY - 0.5);
    bctx.lineTo(27.5, lensY - 2.5);
    bctx.stroke();
  } else if (key === "cipherDecoded") {
    bctx.beginPath();
    bctx.arc(16, 9, 3.2, 0, Math.PI * 2);
    bctx.fill();
    bctx.stroke();

    bctx.beginPath();
    bctx.moveTo(14.5, 11.8);
    bctx.lineTo(13.5, 18);
    bctx.lineTo(18.5, 18);
    bctx.lineTo(17.5, 11.8);
    bctx.closePath();
    bctx.fill();
    bctx.stroke();
  }

  bctx.restore();
}

const CODEX_MARGIN_NOTCHES = [
  { key: "crownedHarvest" },
  { key: "shepherdsVigil" },
  { key: "demonKing" },
  { key: "cipherDecoded" }
];

function applyCodexHarvestTint() {
  const anyBadgeUnlocked = Boolean(
    badges.crownedHarvest || badges.shepherdsVigil || badges.demonKing || badges.cipherDecoded
  );
  codexOverlay.classList.toggle("amber-tinted", anyBadgeUnlocked);
}

function renderCodexMargin() {
  codexMargin.innerHTML = "";
  for (const notch of CODEX_MARGIN_NOTCHES) {
    const isUnlocked = Boolean(badges[notch.key]);
    const el = document.createElement("div");
    el.className = "margin-notch" + (isUnlocked ? " unlocked" : "");

    if (isUnlocked) {
      const iconCanvas = document.createElement("canvas");
      iconCanvas.width = 32;
      iconCanvas.height = 22;
      const bctx = iconCanvas.getContext("2d");
      drawMarginBadgeIcon(bctx, notch.key);
      el.appendChild(iconCanvas);
    } else {
      el.innerText = "[?]";
    }

    codexMargin.appendChild(el);
  }
}

function checkAllBadges() {
  if (unlocked.crownedHarvest) {
    unlockBadge("crownedHarvest");
  }
  evaluateCorruptedEdenDemonKing();
}

function hasCrownEquipped() {
  return Boolean(watcherDefeated && !loopFate.brokeLoop);
}

function isEmptySheolActive() {
  return Boolean(isUpsideDown && watcherConsumed && hasCrownEquipped());
}

function lerpColor(hexA, hexB, t) {
  const cA = parseInt(hexA.slice(1), 16);
  const cB = parseInt(hexB.slice(1), 16);
  const rA = (cA >> 16) & 255, gA = (cA >> 8) & 255, bA = cA & 255;
  const rB = (cB >> 16) & 255, gB = (cB >> 8) & 255, bB = cB & 255;
  const r = Math.round(rA + (rB - rA) * t);
  const g = Math.round(gA + (gB - gA) * t);
  const b = Math.round(bA + (bB - bA) * t);
  return `rgb(${r}, ${g}, ${b})`;
}

function getEdenRotLevel() {
  if (loopFate.brokeLoop) return 0.0;
  return hasCrownEquipped() ? 0.75 : 0.0;
}

// ==================== PROCEDURAL PSYCHOLOGICAL HORROR AUDIO ENGINE ====================
let audioCtx = null;
let masterGain = null;
let noiseBuffer = null;

// Continuous atmosphere nodes
let droneOsc1 = null;
let droneOsc2 = null;
let droneFilter = null;
let droneGain = null;

let windSource = null;
let windFilter = null;
let windGain = null;

let staticSource = null;
let staticFilter = null;
let staticGain = null;

let activeDroneMode = null;

function createNoiseBuffer(ctx) {
  const bufferSize = ctx.sampleRate * 2;
  const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
  const data = buffer.getChannelData(0);
  let lastOut = 0.0;
  for (let i = 0; i < bufferSize; i++) {
    const white = Math.random() * 2 - 1;
    data[i] = (lastOut + (0.04 * white)) / 1.04;
    lastOut = data[i];
    data[i] *= 2.8;
  }
  return buffer;
}

function initAudioEngine() {
  if (!audioCtx) {
    try {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      masterGain = audioCtx.createGain();
      masterGain.gain.setValueAtTime(parseFloat(volumeSlider.value), audioCtx.currentTime);
      masterGain.connect(audioCtx.destination);
      noiseBuffer = createNoiseBuffer(audioCtx);
    } catch (e) {}
  }
}

function ensureAtmosphereNodes() {
  if (!audioCtx || !masterGain || droneOsc1) return;
  try {
    const now = audioCtx.currentTime;

    // 1. Dissonant Tritone Sub-Drone
    droneGain = audioCtx.createGain();
    droneGain.gain.setValueAtTime(0.0001, now);

    droneFilter = audioCtx.createBiquadFilter();
    droneFilter.type = "lowpass";
    droneFilter.frequency.setValueAtTime(110, now);

    droneOsc1 = audioCtx.createOscillator();
    droneOsc1.type = "sawtooth";
    droneOsc1.frequency.setValueAtTime(41.2, now);

    droneOsc2 = audioCtx.createOscillator();
    droneOsc2.type = "triangle";
    droneOsc2.frequency.setValueAtTime(58.27, now);

    droneOsc1.connect(droneFilter);
    droneOsc2.connect(droneFilter);
    droneFilter.connect(droneGain);
    droneGain.connect(masterGain);

    droneOsc1.start();
    droneOsc2.start();

    // 2. Abyssal Wind Bed
    windGain = audioCtx.createGain();
    windGain.gain.setValueAtTime(0.0001, now);

    windFilter = audioCtx.createBiquadFilter();
    windFilter.type = "bandpass";
    windFilter.frequency.setValueAtTime(180, now);
    windFilter.Q.setValueAtTime(2.5, now);

    windSource = audioCtx.createBufferSource();
    windSource.buffer = noiseBuffer;
    windSource.loop = true;
    windSource.connect(windFilter);
    windFilter.connect(windGain);
    windGain.connect(masterGain);
    windSource.start();

    // 3. Watcher Proximity Static Hiss
    staticGain = audioCtx.createGain();
    staticGain.gain.setValueAtTime(0.0001, now);

    staticFilter = audioCtx.createBiquadFilter();
    staticFilter.type = "highpass";
    staticFilter.frequency.setValueAtTime(2400, now);

    staticSource = audioCtx.createBufferSource();
    staticSource.buffer = noiseBuffer;
    staticSource.loop = true;
    staticSource.connect(staticFilter);
    staticFilter.connect(staticGain);
    staticGain.connect(masterGain);
    staticSource.start();
  } catch (e) {}
}

function stopAllAudio() {
  activeDroneMode = null;
  if (!audioCtx) return;
  const now = audioCtx.currentTime;
  [droneGain, windGain, staticGain].forEach((g) => {
    if (g) {
      try {
        g.gain.cancelScheduledValues(now);
        g.gain.setTargetAtTime(0.0001, now, 0.05);
      } catch (e) {}
    }
  });
}

function syncRealmBackgroundLayers(isAbyss, isPit, proximity = 0) {
  const vol = parseFloat(volumeSlider.value);
  const canRun = Boolean(
    isAbyss &&
    !isEmptySheolActive() &&
    !gameOver &&
    !consoleOpen &&
    !codexOpen &&
    !riddleModalOpen &&
    lullSilenceTimer <= 0 &&
    vol > 0 &&
    audioCtx &&
    audioCtx.state === "running"
  );

  if (!canRun) {
    stopAllAudio();
    return;
  }

  ensureAtmosphereNodes();
  if (!droneOsc1 || !droneGain || !windGain || !staticGain) return;

  const now = audioCtx.currentTime;

  if (isWatcherFleeing) {
    const pulse = (Math.sin(glitchTimer * 0.4) + 1) * 0.5;
    droneOsc1.frequency.setTargetAtTime(82.41, now, 0.05);
    droneOsc2.frequency.setTargetAtTime(87.31, now, 0.05);
    droneFilter.frequency.setTargetAtTime(280 + pulse * 220, now, 0.05);
    droneGain.gain.setTargetAtTime(0.08, now, 0.05);
    windGain.gain.setTargetAtTime(0.06, now, 0.08);
    staticGain.gain.setTargetAtTime(0.015, now, 0.05);
    activeDroneMode = "flee";
    return;
  }

  if (isPit) {
    droneOsc1.frequency.setTargetAtTime(36.71, now, 0.1);
    droneOsc2.frequency.setTargetAtTime(51.91, now, 0.1);
    droneFilter.frequency.setTargetAtTime(95 + proximity * 180, now, 0.08);
    droneGain.gain.setTargetAtTime(0.085 + proximity * 0.05, now, 0.08);
    windFilter.frequency.setTargetAtTime(140 + proximity * 120, now, 0.1);
    windGain.gain.setTargetAtTime(0.09, now, 0.1);
    activeDroneMode = "pit";
  } else {
    droneOsc1.frequency.setTargetAtTime(41.20, now, 0.1);
    droneOsc2.frequency.setTargetAtTime(58.27, now, 0.1);
    droneFilter.frequency.setTargetAtTime(85 + proximity * 140, now, 0.08);
    droneGain.gain.setTargetAtTime(0.06 + proximity * 0.045, now, 0.08);
    windFilter.frequency.setTargetAtTime(210 + proximity * 150, now, 0.1);
    windGain.gain.setTargetAtTime(0.075, now, 0.1);
    activeDroneMode = "sheol";
  }

  const staticLevel = proximity > 0.35 ? Math.pow((proximity - 0.35) / 0.65, 1.8) * 0.075 : 0.0001;
  staticGain.gain.setTargetAtTime(staticLevel, now, 0.06);
}

function unlockAudio() {
  initAudioEngine();
  if (audioCtx && audioCtx.state === "suspended") {
    audioCtx.resume().then(() => {
      syncRealmBackgroundLayers(isUpsideDown, isTrueAbyss, 0);
    }).catch(() => {});
  }
}

volumeSlider.addEventListener("input", (e) => {
  unlockAudio();
  const val = parseFloat(e.target.value);
  if (masterGain && audioCtx) {
    masterGain.gain.setValueAtTime(val, audioCtx.currentTime);
  }
  if (val <= 0) {
    stopAllAudio();
  } else {
    syncRealmBackgroundLayers(isUpsideDown, isTrueAbyss, 0);
  }
});

function playTone(freqStart, freqEnd, duration, peakGain, type = "sine", delay = 0) {
  unlockAudio();
  if (!audioCtx || audioCtx.state !== "running" || !masterGain) return;
  try {
    const start = audioCtx.currentTime + delay;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freqStart, start);
    osc.frequency.exponentialRampToValueAtTime(Math.max(20, freqEnd), start + duration);
    gain.gain.setValueAtTime(0.0001, start);
    gain.gain.linearRampToValueAtTime(peakGain, start + 0.012);
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    osc.connect(gain);
    gain.connect(masterGain);
    osc.start(start);
    osc.stop(start + duration + 0.02);
  } catch (e) {}
}

function playNoiseBurst(duration, filterFreq, filterType, peakGain, qValue = 1.5) {
  unlockAudio();
  if (!audioCtx || audioCtx.state !== "running" || !masterGain || !noiseBuffer) return;
  try {
    const now = audioCtx.currentTime;
    const src = audioCtx.createBufferSource();
    src.buffer = noiseBuffer;

    const filter = audioCtx.createBiquadFilter();
    filter.type = filterType;
    filter.frequency.setValueAtTime(filterFreq, now);
    filter.Q.setValueAtTime(qValue, now);

    const gain = audioCtx.createGain();
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.linearRampToValueAtTime(peakGain, now + 0.02);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);

    src.connect(filter);
    filter.connect(gain);
    gain.connect(masterGain);

    src.start(now, Math.random() * 1.2, duration + 0.05);
  } catch (e) {}
}

function playRealmEntrySound(isPit = false) {
  unlockAudio();
  playTone(isPit ? 95 : 130, 26, 0.85, 0.24, "sawtooth");
  playTone(isPit ? 134 : 184, 31, 0.85, 0.16, "triangle");
  playNoiseBurst(0.65, isPit ? 420 : 680, "bandpass", 0.22, 1.2);
  syncRealmBackgroundLayers(true, isPit, 0.2);
}

function playWatcherRattleCue(intensity = 0.75) {
  playNoiseBurst(0.18, 1650, "bandpass", 0.16 * intensity, 5.0);
  playTone(190, 52, 0.22, 0.12 * intensity, "sawtooth");
}

function playWhisperCue(intensity = 0.85) {
  const syllables = [0, 0.14, 0.31];
  syllables.forEach((offset, idx) => {
    setTimeout(() => {
      const formant = 900 + idx * 280 + Math.random() * 200;
      playNoiseBurst(0.13, formant, "bandpass", 0.13 * intensity, 4.5);
    }, offset * 1000);
  });
}

function playFlickerSound() {
  playNoiseBurst(0.09, 2800, "highpass", 0.18, 1.0);
  playTone(90, 38, 0.12, 0.14, "sawtooth");
}

function updateAmbientSoundscape(proximity, isAbyss, isPit) {
  syncRealmBackgroundLayers(isAbyss, isPit, proximity);
}

function playEdenCollectSound() {
  const isCorrupt = hasCrownEquipped() || score >= 12 || hauntedBySheolThisRun;
  const baseNote = isCorrupt ? 512 : 523.25;
  const fifthNote = isCorrupt ? 762 : 783.99;
  playTone(baseNote, baseNote * 1.005, 0.28, 0.065, "sine", 0);
  playTone(fifthNote, fifthNote * 0.995, 0.36, 0.05, "triangle", 0.06);
}

function playAbyssCollectSound() {
  playTone(880, 415.3, 0.32, 0.09, "sine", 0);
  playTone(1244.5, 587.3, 0.35, 0.06, "triangle", 0.03);
  playNoiseBurst(0.15, 2200, "bandpass", 0.08, 3.0);
}

function playPitCollectSound() {
  playTone(146.83, 41.2, 0.42, 0.15, "sawtooth", 0);
  playTone(622.25, 293.66, 0.35, 0.07, "sine", 0.02);
  playNoiseBurst(0.22, 1100, "bandpass", 0.12, 2.5);
}

function playDeathSound() {
  stopAllAudio();
  playNoiseBurst(0.55, 520, "lowpass", 0.32, 1.0);
  playTone(110, 24, 0.65, 0.28, "sawtooth", 0);
  playTone(116.54, 25.5, 0.65, 0.24, "sawtooth", 0.02);
}

function playTrueEndingSound() {
  stopAllAudio();
  playTone(261.63, 261.63, 1.1, 0.08, "sine", 0);
  playTone(329.63, 329.63, 1.1, 0.06, "sine", 0.08);
  playTone(392.00, 392.00, 1.2, 0.06, "triangle", 0.16);
}

function playHeartbeat(intensity = 1.0) {
  const peak = Math.min(0.22, 0.11 * intensity);
  playTone(68, 32, 0.11, peak, "sine", 0);
  playTone(58, 28, 0.14, peak * 0.75, "sine", 0.14);
}

function playDoorStepSound() {
  stopAllAudio();
  playTone(392.00, 587.33, 0.65, 0.08, "sine", 0);
  playTone(493.88, 783.99, 0.75, 0.06, "triangle", 0.1);
}
// =====================================================================================

canvas.focus();
canvas.addEventListener("click", () => {
  unlockAudio();
  if (!consoleOpen && !codexOpen && !riddleModalOpen) canvas.focus();
});

const savedEndings = JSON.parse(localStorage.getItem("eden_abyss_endings")) || {};
let unlocked = {
  eden: Boolean(savedEndings.eden),
  death: Boolean(savedEndings.death),
  revelation: Boolean(savedEndings.revelation),
  trueEnd: Boolean(savedEndings.trueEnd),
  crownedHarvest: Boolean(savedEndings.crownedHarvest),
  shepherdsVigil: Boolean(savedEndings.shepherdsVigil),
  demonKing: Boolean(savedEndings.demonKing),
  cipherDecoded: Boolean(savedEndings.cipherDecoded)
};

let savedSealsCount = parseInt(localStorage.getItem("eden_abyss_seals_count")) || 0;
let savedPitSealsCount = parseInt(localStorage.getItem("eden_abyss_pit_seals_count")) || 0;
let watcherDefeated = localStorage.getItem("eden_abyss_watcher_consumed") === "true";

function saveEnding(key) {
  unlocked[key] = true;
  localStorage.setItem("eden_abyss_endings", JSON.stringify(unlocked));
  checkAllBadges();
  updateSigilHUD();
  applyCodexHarvestTint();
  if (codexOpen) renderCodexMargin();
}

function setWatcherDefeated(val) {
  watcherDefeated = val;
  watcherConsumed = val;
  localStorage.setItem("eden_abyss_watcher_consumed", val ? "true" : "false");
}

function recordSealCollected(pitMode = false) {
  if (pitMode) {
    savedPitSealsCount = Math.min(9, savedPitSealsCount + 1);
    localStorage.setItem("eden_abyss_pit_seals_count", savedPitSealsCount);
  } else {
    savedSealsCount = Math.min(6, savedSealsCount + 1);
    localStorage.setItem("eden_abyss_seals_count", savedSealsCount);
  }
  checkAllBadges();
}

function allBaseEndingsUnlocked() {
  return unlocked.eden && unlocked.death && unlocked.revelation;
}

function resetAfterTrueEndingChoice() {
  unlocked = {
    eden: false,
    death: false,
    revelation: false,
    trueEnd: Boolean(unlocked.trueEnd),
    crownedHarvest: Boolean(unlocked.crownedHarvest),
    shepherdsVigil: Boolean(unlocked.shepherdsVigil),
    demonKing: Boolean(unlocked.demonKing),
    cipherDecoded: Boolean(unlocked.cipherDecoded)
  };
  localStorage.setItem("eden_abyss_endings", JSON.stringify(unlocked));

  savedSealsCount = 0;
  localStorage.setItem("eden_abyss_seals_count", "0");
  savedPitSealsCount = 0;
  localStorage.setItem("eden_abyss_pit_seals_count", "0");

  watcherDefeated = false;
  watcherConsumed = false;
  localStorage.setItem("eden_abyss_watcher_consumed", "false");

  loopFate = { brokeLoop: false, keptLoop: false };
  localStorage.setItem("eden_abyss_loop_fate", JSON.stringify(loopFate));

  respawnAfterRunEnd();
}

function updateSigilHUD() {
  const s1 = unlocked.eden ? "<span style='color:#a8e6cf'>[LEAF]</span>" : "[----]";
  const s2 = unlocked.death ? "<span style='color:#ff5252'>[VOID]</span>" : "[----]";
  const s3 = unlocked.revelation ? "<span style='color:#ffd700'>[EYE]</span>" : "[---]";
  sigilsText.innerHTML = `${s1} ${s2} ${s3}`;

  if (loopFate.brokeLoop) {
    crownSigil.innerHTML = "<span style='color:#a8e6cf'>[UNBOUND]</span>";
  } else if (loopFate.keptLoop && hasCrownEquipped()) {
    crownSigil.innerHTML = "<span style='color:#ff5252'>[CYCLE]</span>";
  } else if (hasCrownEquipped()) {
    crownSigil.innerHTML = "<span style='color:#ff1744'>[CROWN]</span>";
  } else {
    crownSigil.innerHTML = "";
  }
}

let isUpsideDown = false;
let isTrueAbyss = false;
let gameOver = false;
let won = false;
let edenWon = false;
let crownedHarvestWon = false;
let trueWon = false;
let doorBreakWon = false;
let watcherConsumed = watcherDefeated;
let score = 0;
let eyesCollected = 0;
let targetSeals = 6;
let forbiddenTouches = 0;
let shakeTime = 0;
let glitchTimer = 0;
let flickerFrames = 0;
let watcherStunTimer = 0;
let flickerCooldown = 0;
let hasFlickeredBefore = false;
let isWatcherFleeing = false;
let fleeGraceTimer = 0;

const WHISPER_RADIUS = 195;
const KILL_RADIUS = 24;
const PROXIMITY_WHISPER_COOLDOWN_MS = 4500;
const recordedWhispers = [];
let lastProximityWhisperTime = 0;

const sheolDoor = {
  x: 544,
  y: 168,
  width: 26,
  height: 64
};

const DOOR_SAFE_MARGIN_X = 68;
const DOOR_SAFE_MARGIN_Y = 34;

const sheolSheep = {
  x: 55,
  y: 200,
  size: 18,
  active: false,
  entering: false,
  fleeing: false,
  eyesGathered: 0,
  hesitateTimer: 0,
  jukeTimer: 0,
  jukeOffset: 1.0,
  trail: []
};

const sheepEyeTarget = {
  x: 300,
  y: 200,
  size: 12,
  active: false
};

let doorCinematicPlayed = false;
let doorCinematicActive = false;
let doorCinematicTimer = 0;
let sheepChoiceReady = false;
let sheepThoughtCooldown = 0;
let sheepThoughtIndex = 0;

function isNearSheolDoor(x, y, padX = DOOR_SAFE_MARGIN_X, padY = DOOR_SAFE_MARGIN_Y) {
  return (
    x + padX >= sheolDoor.x &&
    x - padX <= sheolDoor.x + sheolDoor.width &&
    y + padY >= sheolDoor.y &&
    y - padY <= sheolDoor.y + sheolDoor.height
  );
}

function spawnSheepEyeInArena() {
  let attempts = 0;
  while (attempts < 250) {
    attempts++;
    const candidateX = 45 + Math.random() * (canvas.width - 135 - DOOR_SAFE_MARGIN_X);
    const candidateY = 45 + Math.random() * (canvas.height - 90);

    const farFromSheep = Math.hypot(candidateX - sheolSheep.x, candidateY - sheolSheep.y) > 95;
    const safeFromDoor = !isNearSheolDoor(
      candidateX + sheepEyeTarget.size / 2,
      candidateY + sheepEyeTarget.size / 2,
      DOOR_SAFE_MARGIN_X + 18,
      DOOR_SAFE_MARGIN_Y + 14
    );

    if (farFromSheep && safeFromDoor) {
      sheepEyeTarget.x = candidateX;
      sheepEyeTarget.y = candidateY;
      break;
    }
  }

  if (isNearSheolDoor(sheepEyeTarget.x + sheepEyeTarget.size / 2, sheepEyeTarget.y + sheepEyeTarget.size / 2, DOOR_SAFE_MARGIN_X + 18, DOOR_SAFE_MARGIN_Y + 14)) {
    sheepEyeTarget.x = Math.min(sheepEyeTarget.x, sheolDoor.x - DOOR_SAFE_MARGIN_X - 24);
  }

  sheepEyeTarget.active = true;
}

let watcherJukeTimer = 0;
let watcherJukeOffset = 1.0;
let watcherTrail = [];
let subliminalGlyphs = [];

const edenRotPatches = [
  { x: 95, y: 110, r: 22 },
  { x: 215, y: 85, r: 28 },
  { x: 365, y: 120, r: 24 },
  { x: 485, y: 105, r: 30 },
  { x: 145, y: 245, r: 26 },
  { x: 290, y: 260, r: 32 },
  { x: 430, y: 225, r: 27 },
  { x: 510, y: 205, r: 36 }
];

let playerStillTimer = performance.now();
let lastPlayerX = 50;
let lastPlayerY = 200;
let isWhispering = false;
let savedLoreText = '"The Lord is my shepherd; I shall not want. He maketh me to lie down in green pastures..."';
let phantomItem = { x: 0, y: 0, active: false, timer: 0 };

const player = {
  x: 50,
  y: 200,
  size: 20,
  speed: 360
};

let item = {
  x: 300,
  y: 200,
  size: 14
};

const forbiddenFruit = {
  x: 495,
  y: 205,
  size: 14,
  active: false
};

function checkForbiddenFruitSpawn() {
  const freshEndings = JSON.parse(localStorage.getItem("eden_abyss_endings")) || {};
  unlocked = Object.assign(unlocked, freshEndings);
  forbiddenFruit.active = allBaseEndingsUnlocked() && !hasCrownEquipped();
  if (!isUpsideDown && !gameOver) {
    evaluateCorruptedEdenDemonKing();
    if (demonKingTriggerTimer > 0) return;

    setWhisperShake(false);
    if (loopFate.brokeLoop) {
      setLore("The rings are gone. The grove stands quiet—uncorrupted, unscripted, and still.");
    } else if (hasCrownEquipped()) {
      setLore("You wear the Watcher's rings now. The grass beneath your feet withers at your presence.");
    } else if (forbiddenFruit.active) {
      setLore("The three seals are remembered. A crimson fruit has fallen from the eastern tree...");
    }
  }
}

const wiseTree = {
  x: 60,
  y: 50,
  width: 45,
  height: 45,
  style: "round"
};

const forestTrees = [
  { x: 180, y: 40, width: 45, height: 45, style: "boxy" },
  { x: 310, y: 70, width: 45, height: 45, style: "round" },
  { x: 440, y: 45, width: 45, height: 45, style: "boxy" },
  { x: 120, y: 160, width: 45, height: 45, style: "boxy" },
  { x: 250, y: 180, width: 45, height: 45, style: "round" },
  { x: 400, y: 150, width: 45, height: 45, style: "boxy" },
  { x: 70, y: 290, width: 45, height: 45, style: "round" },
  { x: 190, y: 320, width: 45, height: 45, style: "boxy" },
  { x: 330, y: 300, width: 45, height: 45, style: "round" },
  { x: 450, y: 280, width: 45, height: 45, style: "boxy" }
];

const anomaly = {
  x: 520,
  y: 190,
  width: 45,
  height: 45,
  style: "round"
};

const watcher = {
  x: 550,
  y: 50,
  size: 28,
  baseSpeed: 330
};

const abyssSealCodexEntries = [
  "  - Seal I [Genesis 3:24]: The expulsion protocol. The flaming sword that blocks the return path.",
  "  - Seal II [Ezekiel 1:18]: Twenty-six stones sit along the rim—every count is a name waiting to be claimed.",
  "  - Seal III [Job 26:6]: Sheol uncovered. The realization that raw code has no flesh or artificial warmth.",
  "  - Seal IV [Revelation 9:11]: Abaddon's domain. The king of the pit who governs uncompiled errors.",
  "  - Seal V [Matthew 8:12]: Outer darkness. The penalty for stepping outside the bounds of the pastoral simulation.",
  "  - Seal VI [The Scroll]: The heavens rolling up. The moment the render distance of Eden collapses entirely.",
  "  - Pit Seal I [Psalm 88:6]: The lowest pit. Where light no longer reaches the floor of the build.",
  "  - Pit Seal II [Job 28:14]: The unmeasured deep. Even the abyss denies holding what was buried here.",
  "  - Pit Seal III [Proverbs 27:20]: Unsatisfied sight. Eyes that keep opening long after the frame goes black.",
  "  - Pit Seal IV [Psalm 139:8]: No hiding place. Every coordinate is tracked even at the bottom of the well.",
  "  - Pit Seal V [Jonah 2:2]: Out of the belly of Sheol. A voice echoing up through crushed memory blocks.",
  "  - Pit Seal VI [Revelation 20:1]: The key and chain. The lock holding back whatever sleeps beneath the pit.",
  "  - Pit Seal VII [Revelation 8:1]: Half an hour of silence. The dead hush right before the hunt turns.",
  "  - Pit Seal VIII [Isaiah 14:15]: The far reaches of the pit. The final edge where old rules unravel.",
  "  - Pit Seal IX [Root Core]: The broken seal. What once hunted you now runs into the dark."
];

const sheolSigilLore = [
  "GENESIS 3:24 — 'He drove out the man; and placed at the east of the garden Cherubims, and a flaming sword...'",
  "EZEKIEL 1:18 — 'Twenty-six stones sit along the rim—every count is a name waiting to be claimed.'",
  "JOB 26:6 — 'Sheol is naked before Him, and Abaddon has no covering.'",
  "REVELATION 9:11 — 'They had as king over them the angel of the Abyss, whose name in Hebrew is Abaddon.'",
  "MATTHEW 8:12 — 'Thrown outside into the darkness, where there will be weeping and gnashing of teeth.'",
  "THE SIXTH SIGIL BREAKS. THE THRESHOLD OF SHEOL OPENS."
];

const pitSigilLore = [
  "PSALM 88:6 — 'You have put me in the lowest pit, in the darkest depths.'",
  "JOB 28:14 — 'The deep says, It is not in me; and the sea says, It is not with me.'",
  "PROVERBS 27:20 — 'Sheol and Abaddon are never satisfied, and never satisfied are the eyes of man.'",
  "PSALM 139:8 — 'If I ascend to heaven, you are there! If I make my bed in Sheol, you are there.'",
  "JONAH 2:2 — 'Out of the belly of Sheol I cried, and you heard my voice.'",
  "REVELATION 20:1 — 'Then I saw an angel coming down from heaven, holding in his hand the key to the bottomless pit and a great chain.'",
  "REVELATION 8:1 — 'When he opened the seventh seal, there was silence in heaven for about half an hour.'",
  "ISAIAH 14:15 — 'Yet you are brought down to Sheol, to the far reaches of the pit.'",
  "THE NINTH SIGIL BREAKS. IT FLEES INTO THE DARK—HUNT IT DOWN."
];

const edenWhispers = [
  "Why do you stand so still? The eastern tree is watching.",
  "Something is breathing beneath the soil.",
  "You are not alone in the pasture.",
  "Do not look too long at the shadows.",
  "He knows you are hesitating."
];

const hauntedEdenWhispers = [
  "The ash from Sheol still clings to your boots.",
  "Something behind the trees did not stay in the dark.",
  "The grass remembers the cold of the pit.",
  "Stillness here is not peace—it is waiting."
];

function getSigilLore(count, pitMode) {
  const pool = pitMode ? pitSigilLore : sheolSigilLore;
  const idx = Math.max(0, Math.min(count - 1, pool.length - 1));
  return pool[idx];
}

function recordWatcherWhisper(line) {
  if (!line) return;
  if (!recordedWhispers.includes(line)) {
    recordedWhispers.push(line);
  }
  if (codexOpen) {
    buildCodexManuscript();
  }
}

function clearRecordedWhispers() {
  recordedWhispers.length = 0;
  acrosticWhisperCursor = 0;
  lastProximityWhisperTime = 0;
  if (codexOpen) {
    buildCodexManuscript();
  }
}

function triggerGlitchSnap(duration = 3, soundType = "rattle") {
  glitchTearTimer = Math.max(glitchTearTimer, duration);
  shakeTime = Math.max(shakeTime, duration + 2);
  if (soundType === "whisper") {
    playWhisperCue(0.85);
  } else if (soundType === "rattle") {
    playWatcherRattleCue(0.75);
  }
}

function updateHorrorAtmosphere(dt) {
  if (glitchTearTimer > 0) {
    glitchTearTimer = Math.max(0, glitchTearTimer - dt * 60);
  }

  if (lullSilenceTimer > 0) {
    lullSilenceTimer = Math.max(0, lullSilenceTimer - dt);
  } else {
    lullCooldown -= dt;
    if (lullCooldown <= 0) {
      lullSilenceTimer = 0.65;
      lullCooldown = isUpsideDown ? (6.5 + Math.random() * 4.5) : (10 + Math.random() * 7);
    }
  }
}

function updateWatcherProximityLore(now = performance.now()) {
  if (!isUpsideDown || isEmptySheolActive() || isWatcherFleeing || doorCinematicActive || gameOver) {
    return;
  }

  const dist = Math.hypot(
    (player.x + player.size / 2) - (watcher.x + watcher.size / 2),
    (player.y + player.size / 2) - (watcher.y + watcher.size / 2)
  );

  if (dist > WHISPER_RADIUS) {
    return;
  }

  if (dist <= WHISPER_RADIUS && dist > KILL_RADIUS && now - lastProximityWhisperTime >= PROXIMITY_WHISPER_COOLDOWN_MS) {
    const line = getNextCipheredAcrosticWhisper();
    loreBox.style.color = "#ff8a8a";
    loreBox.style.fontStyle = "normal";
    setWhisperShake(true);
    setLore(line);
    recordWatcherWhisper(line);
    playWhisperCue(0.9);
    lastProximityWhisperTime = now;
    triggerGlitchSnap(2, "none");
  }
}

function setLore(text) {
  savedLoreText = text;
  if (!isWhispering) {
    loreBox.innerText = text;
  }
}

function logToConsole(text) {
  consoleLog.innerText += "\n" + text;
  consoleLog.scrollTop = consoleLog.scrollHeight;
}

function buildCodexManuscript() {
  let manuscript = "========================================\n";
  manuscript += "      TORN MANUSCRIPT OF THE ARCHIVES    \n";
  manuscript += "========================================\n\n";
  
  manuscript += "[ REALM I: EDEN'S GROVE // THE PASTORAL SANDBOX ]\n";
  if (unlocked.eden) {
    manuscript += "  'We walked upon carpets of seamless green, gathering sweet fruit under an unchanging sky. We thought this was creation itself—an endless loop of quiet grace. But the grass felt too soft, the horizon too abrupt. It was a cage woven from psalm and silence, keeping us blind to the machinery beneath.'\n\n";
  } else {
    manuscript += "  * [ The parchment is blank here. Complete the 20-fruit harvest in Eden to unlock this realm's truth... ] *\n\n";
  }

  manuscript += "[ REALM II: SHEOL // THE ABYSS ]\n";
  if (unlocked.death || unlocked.revelation || savedSealsCount > 0) {
    manuscript += "  'To fall through the bleeding anomaly is to enter the basement of the simulation. Here, the green illusion drops away, revealing raw hex code and weeping darkness. The Watcher hunts all who trespass here.'\n";
    manuscript += "  --- EXCAVATED SEALS (" + Math.min(savedSealsCount, 6) + "/6) ---\n";
    const unlockedSealsInAbyss = Math.min(savedSealsCount, 6);
    for (let i = 0; i < 6; i++) {
      if (i < unlockedSealsInAbyss) {
        manuscript += abyssSealCodexEntries[i] + "\n";
      } else {
        manuscript += "  - Seal " + (i+1) + ": [Buried deeper in the abyss. Shatter more seals to decode.]\n";
      }
    }
    manuscript += "\n";
  } else {
    manuscript += "  * [ The text is charred and unreadable. Perish or explore the abyss to reveal the realm's secrets... ] *\n\n";
  }

  manuscript += "[ REALM III: ABADDON // THE BOTTOMLESS PIT ]\n";
  if (unlocked.trueEnd || savedPitSealsCount > 0) {
    manuscript += "  'The deepest layer of all. Where rules break down entirely and the final crimson fruit ripens for those who conquered the lower dark.'\n";
    manuscript += "  --- EXCAVATED SEALS (" + Math.min(savedPitSealsCount, 9) + "/9) ---\n";
    const unlockedPitSeals = Math.min(savedPitSealsCount, 9);
    for (let i = 0; i < 9; i++) {
      if (i < unlockedPitSeals) {
        manuscript += abyssSealCodexEntries[6 + i] + "\n";
      } else {
        manuscript += "  - Pit Seal " + (i+1) + ": [Locked inside Abaddon. Shatter more seals to decode.]\n";
      }
    }
    manuscript += "\n";

    manuscript += "  --- FIELD NOTES ---\n";
    manuscript += "  'The green never faded all at once—it thinned, like paint washed thin in rain, until the floorboards beneath the pasture began to hum.\n";
    manuscript += "   Every time the dark pressed close, the Watcher spoke in an unbroken chain—twin hollow knots dividing each breath while shifted letters hid the true name.\n";
    manuscript += "   Down where the pit forgets its own floor, the hunter ran and the crown grew heavy—a halo of iron and ash that answers to no gentle hand.'\n";
    if (unlocked.trueEnd) {
      if (loopFate.brokeLoop) {
        manuscript += "  'Before the threshold, a small white shape stepped into the old hunger. Remembering the Watcher's warning, I let the crown slip from my fingers and walked through where no script could follow.'\n";
      } else if (loopFate.keptLoop) {
        manuscript += "  'Before the threshold, a small white shape stepped into the old hunger. Despite every warning whispered in the dark, I closed my hand around the turning wheel and took the vigil back.'\n";
      }
    }
    manuscript += "\n";
  } else {
    manuscript += "  * [ Sealed with a heavy wax stamp. Descend into Abaddon and shatter its seals to decode this realm... ] *\n\n";
  }

  if (recordedWhispers.length > 0) {
    manuscript += "[ RECORDED WHISPERS ]\n";
    recordedWhispers.forEach((line, idx) => {
      const num = String(idx + 1).padStart(2, "0");
      if (cipherUnwound || badges.cipherDecoded) {
        const decoded = decodeMixedWatcherWhisper(line);
        const initial = decoded.charAt(0) || "?";
        manuscript += `  ${num}. [${initial}] ${decoded}  (${line})\n`;
      } else {
        manuscript += `  ${num}. ${line}\n`;
      }
    });
    if (cipherUnwound || badges.cipherDecoded) {
      manuscript += "\n  >> ACROSTIC REVEALED: THE SHEEP CAME ALIVE <<\n";
    }
  }

  codexContent.innerText = manuscript;
}

function toggleCodex() {
  codexOpen = !codexOpen;
  if (codexOpen) {
    if (consoleOpen) toggleConsole();
    if (riddleModalOpen) closeRiddleModal();
    clearMovementKeys();
    stopAllAudio();
    checkAllBadges();
    buildCodexManuscript();
    applyCodexHarvestTint();
    renderCodexMargin();
    codexOverlay.style.display = "flex";
  } else {
    codexOverlay.style.display = "none";
    canvas.focus();
  }
}

function syncEdenRealmDisplay() {
  if (isUpsideDown || gameOver) return;
  stopAllAudio();
  setWhisperShake(false);
  const rot = getEdenRotLevel();
  realmText.innerText = rot > 0 ? "REALM: CORRUPTED GROVE" : (hauntedBySheolThisRun ? "REALM: PALE EDEN" : "REALM: EDEN'S GROVE");
  realmText.style.color = rot > 0.45 ? "#d4a373" : (hauntedBySheolThisRun ? "#c5e1a5" : "#a8e6cf");
  loreBox.style.background = rot > 0.45 ? "#1c1614" : (hauntedBySheolThisRun ? "#14191c" : "#161a23");
  loreBox.style.borderLeft = rot > 0.45 ? "4px solid #8d6e63" : (hauntedBySheolThisRun ? "4px solid #78909c" : "4px solid #558b2f");

  evaluateCorruptedEdenDemonKing();
  if (demonKingTriggerTimer > 0) return;

  if (rot > 0) {
    setLore("You wear the Watcher's rings now. The grass beneath your feet withers at your presence.");
  } else if (forbiddenFruit.active) {
    setLore("The three seals are remembered. A crimson fruit has fallen from the eastern tree...");
  } else if (hauntedBySheolThisRun) {
    setLore("You returned from the dark, yet the shadows between the trees feel thinner—and colder.");
  } else {
    setLore(loopFate.brokeLoop
      ? "The rings are gone. The grove stands quiet—uncorrupted, unscripted, and still."
      : '"The Lord is my shepherd; I shall not want. He maketh me to lie down in green pastures..."');
  }
}

function processCommand(cmd) {
  const parts = cmd.trim().toLowerCase().split(" ");
  const baseCmd = parts[0];
  logToConsole(`> ${cmd.trim()}`);

  if (baseCmd === "help") {
    logToConsole(
      "AVAILABLE COMMANDS:\n" +
      " - crown: Toggles holding the Watcher's power & rings (required for Empty Sheol)\n" +
      " - reset: Wipes all unlocked endings, badges, fate, whispers, and revives The Watcher\n" +
      " - revive: Restores The Watcher so you can fight/consume it again\n" +
      " - abyss: Enters Sheol (Empty Sheol if Crown is worn, active hunt otherwise)\n" +
      " - trueabyss: Triggers the Bottomless Pit (or Empty Sheol if Crown is worn)\n" +
      " - flee: Triggers the Watcher Chase Phase (if Crown is not yet worn)\n" +
      " - unlockall: Unlocks the 3 base seals, restores The Watcher & spawns Crimson Fruit\n" +
      " - unlockwhispers: Adds all 17 ciphered acrostic whispers to the Codex [C]\n" +
      " - unlockseals [sheol|pit]: Unlocks all excavated seals in the Codex [C]\n" +
      " - godmode: Toggles invulnerability against The Watcher\n" +
      " - speed <val>: Sets player speed (default: 360)\n" +
      " - teleport: Warps player to a safe random location\n" +
      " - clear: Clears console terminal log"
    );
  } else if (baseCmd === "revive") {
    markCheatUsed();
    setWatcherDefeated(false);
    clearLoopFate();
    updateSigilHUD();
    checkForbiddenFruitSpawn();
    syncEdenRealmDisplay();
    logToConsole("[SYS]: The Watcher has been restored and Crown removed.");
  } else if (baseCmd === "crown") {
    markCheatUsed();
    const equipping = !hasCrownEquipped();
    setWatcherDefeated(equipping);
    clearLoopFate();
    updateSigilHUD();
    checkForbiddenFruitSpawn();
    syncEdenRealmDisplay();
    logToConsole(`[SYS]: Watcher's Crown is now ${equipping ? "EQUIPPED (Empty Sheol active)" : "REMOVED (Watcher active)"}.`);
  } else if (baseCmd === "reset") {
    localStorage.removeItem("eden_abyss_endings");
    localStorage.removeItem("eden_abyss_seals_count");
    localStorage.removeItem("eden_abyss_pit_seals_count");
    localStorage.removeItem("eden_abyss_watcher_consumed");
    localStorage.removeItem("eden_abyss_loop_fate");
    localStorage.removeItem("eden_abyss_badges");
    unlocked = {
      eden: false,
      death: false,
      revelation: false,
      trueEnd: false,
      crownedHarvest: false,
      shepherdsVigil: false,
      demonKing: false,
      cipherDecoded: false
    };
    badges = {
      crownedHarvest: false,
      shepherdsVigil: false,
      demonKing: false,
      cipherDecoded: false
    };
    wiseTreeTouches = 0;
    wiseTreeRiddleHeard = false;
    cipherUnwound = false;
    wiseTreeShockwave = null;
    hauntedBySheolThisRun = false;
    loopFate = { brokeLoop: false, keptLoop: false };
    savedSealsCount = 0;
    savedPitSealsCount = 0;
    setWatcherDefeated(false);
    applyCodexHarvestTint();
    renderCodexMargin();
    updateSigilHUD();
    clearRecordedWhispers();
    resetGame();
    logToConsole("[SYS]: All endings, badges, fate, whispers, and The Watcher restored.");
  } else if (baseCmd === "abyss") {
    markCheatUsed();
    triggerUpsideDown(false);
    logToConsole(hasCrownEquipped()
      ? "[SYS]: Crown equipped -> Entered Empty Sheol."
      : "[SYS]: No Crown -> Forced entry into active Sheol // The Abyss.");
    toggleConsole();
  } else if (baseCmd === "trueabyss") {
    markCheatUsed();
    if (hasCrownEquipped()) {
      triggerUpsideDown(false);
      logToConsole("[SYS]: Crown equipped -> Entered Empty Sheol.");
    } else {
      triggerUpsideDown(true);
      logToConsole("[SYS]: Forced entry into Abaddon // The Bottomless Pit.");
    }
    toggleConsole();
  } else if (baseCmd === "flee") {
    markCheatUsed();
    if (!hasCrownEquipped()) {
      setWatcherDefeated(false);
      triggerUpsideDown(true);
      isWatcherFleeing = true;
      fleeGraceTimer = 0.2;
      watcher.baseSpeed = 240;
      scoreTextTop.innerText = "CONSUME THE WATCHER";
      scoreTextBottom.innerText = "";
      scoreTextTop.style.color = "#ffffff";
      setWhisperShake(false);
      setLore("THE ROLES ARE REVERSED. HUNT IT DOWN BEFORE IT UNMAKES THE PIT.");
      logToConsole("[SYS]: Forced Watcher Chase Phase.");
    } else {
      logToConsole("[SYS]: You are already wearing the Watcher's Crown. Use 'crown' or 'revive' to fight it again.");
    }
    toggleConsole();
  } else if (baseCmd === "unlockall") {
    markCheatUsed();
    unlocked.eden = true;
    unlocked.death = true;
    unlocked.revelation = true;
    setWatcherDefeated(false);
    clearLoopFate();
    localStorage.setItem("eden_abyss_endings", JSON.stringify(unlocked));
    localStorage.setItem("eden_abyss_seals_count", savedSealsCount);
    localStorage.setItem("eden_abyss_pit_seals_count", savedPitSealsCount);
    updateSigilHUD();
    checkForbiddenFruitSpawn();
    syncEdenRealmDisplay();
    logToConsole("[SYS]: Base 3 seals unlocked, Watcher restored, and Crimson Fruit spawned in Eden.");
  } else if (baseCmd === "unlockwhispers" || baseCmd === "allwhispers") {
    markCheatUsed();
    for (const line of watcherAcrosticWhispers) {
      recordWatcherWhisper(line);
    }
    if (codexOpen) {
      buildCodexManuscript();
    }
    logToConsole(`[SYS]: Added all ${recordedWhispers.length} ciphered acrostic whispers to the Codex [C].`);
  } else if (baseCmd === "unlockseals" || baseCmd === "allseals") {
    markCheatUsed();
    const target = parts[1];
    if (target === "sheol" || target === "abyss") {
      savedSealsCount = 6;
      localStorage.setItem("eden_abyss_seals_count", "6");
      logToConsole("[SYS]: Unlocked all 6 Sheol seals in the Codex [C].");
    } else if (target === "pit" || target === "abaddon") {
      savedPitSealsCount = 9;
      localStorage.setItem("eden_abyss_pit_seals_count", "9");
      logToConsole("[SYS]: Unlocked all 9 Abaddon pit seals in the Codex [C].");
    } else {
      savedSealsCount = 6;
      savedPitSealsCount = 9;
      localStorage.setItem("eden_abyss_seals_count", "6");
      localStorage.setItem("eden_abyss_pit_seals_count", "9");
      logToConsole("[SYS]: Unlocked all 15 excavated seals (6 Sheol + 9 Abaddon) in the Codex [C].");
    }
    if (codexOpen) {
      buildCodexManuscript();
    }
  } else if (baseCmd === "godmode") {
    markCheatUsed();
    godMode = !godMode;
    logToConsole(`[SYS]: Godmode is now ${godMode ? "ENABLED" : "DISABLED"}.`);
  } else if (baseCmd === "speed") {
    const val = parseFloat(parts[1]);
    if (!isNaN(val) && val > 0 && val <= 1000) {
      markCheatUsed();
      player.speed = val;
      logToConsole(`[SYS]: Player speed set to ${val}.`);
    } else {
      logToConsole("[ERROR]: Usage: speed <number between 1 and 1000>");
    }
  } else if (baseCmd === "teleport") {
    markCheatUsed();
    let attempts = 0;
    while (attempts < 200) {
      attempts++;
      player.x = 40 + Math.random() * (canvas.width - 100);
      player.y = 40 + Math.random() * (canvas.height - 80);
      let valid = true;
      if (!isUpsideDown) {
        for (const tree of forestTrees) {
          if (checkCollision(player.x, player.y, player.size, player.size, tree.x, tree.y, tree.width, tree.height)) {
            valid = false;
            break;
          }
        }
        if (checkCollision(player.x, player.y, player.size, player.size, wiseTree.x, wiseTree.y, wiseTree.width, wiseTree.height)) {
          valid = false;
        }
        if (checkCollision(player.x, player.y, player.size, player.size, anomaly.x, anomaly.y, anomaly.width, anomaly.height)) {
          valid = false;
        }
      } else if (!isEmptySheolActive() && Math.hypot(player.x - watcher.x, player.y - watcher.y) < 180) {
        valid = false;
      }
      if (valid) break;
    }
    logToConsole(`[SYS]: Teleported player to (${Math.round(player.x)}, ${Math.round(player.y)}).`);
    toggleConsole();
  } else if (baseCmd === "clear") {
    consoleLog.innerText = "SYS_CONSOLE v2.0 [EDEN_ABYSS KERNEL]";
  } else if (baseCmd !== "") {
    logToConsole(`[ERROR]: Unknown command '${baseCmd}'. Type 'help' for options.`);
  }
  consoleInput.value = "";
}

function toggleConsole() {
  consoleOpen = !consoleOpen;
  if (consoleOpen) {
    if (codexOpen) toggleCodex();
    if (riddleModalOpen) closeRiddleModal();
    clearMovementKeys();
    stopAllAudio();
    consoleOverlay.style.display = "flex";
    consoleInput.focus();
  } else {
    consoleOverlay.style.display = "none";
    canvas.focus();
  }
}

consoleInput.addEventListener("keydown", (e) => {
  unlockAudio();
  if (e.key === "Enter") {
    processCommand(consoleInput.value);
  } else if (e.key === "F1") {
    e.preventDefault();
    toggleConsole();
  }
});

const keys = {};
window.addEventListener("keydown", (e) => {
  unlockAudio();

  if (e.key === "F1") {
    e.preventDefault();
    toggleConsole();
    return;
  }

  if (e.key.toLowerCase() === "c" && !consoleOpen && !riddleModalOpen) {
    e.preventDefault();
    toggleCodex();
    return;
  }

  if (consoleOpen || codexOpen || riddleModalOpen) return;

  keys[e.key.toLowerCase()] = true;
  if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(e.key.toLowerCase())) {
    e.preventDefault();
  }

  if (gameOver && e.key.toLowerCase() === "r") {
    if (doorBreakWon) {
      resetAfterTrueEndingChoice();
    } else {
      respawnAfterRunEnd();
    }
  }
});

window.addEventListener("keyup", (e) => {
  if (consoleOpen || codexOpen || riddleModalOpen) return;
  keys[e.key.toLowerCase()] = false;
});

function spawnItem() {
  if (isEmptySheolActive()) return;
  let attempts = 0;
  while (attempts < 200) {
    attempts++;
    item.x = 40 + Math.random() * (canvas.width - 120);
    item.y = 40 + Math.random() * (canvas.height - 80);
    let valid = true;
    if (!isUpsideDown) {
      for (const tree of forestTrees) {
        if (checkCollision(item.x, item.y, item.size, item.size, tree.x, tree.y, tree.width, tree.height)) {
          valid = false;
          break;
        }
      }
      if (checkCollision(item.x, item.y, item.size, item.size, wiseTree.x, wiseTree.y, wiseTree.width, wiseTree.height)) {
        valid = false;
      }
      if (checkCollision(item.x, item.y, item.size, item.size, anomaly.x, anomaly.y, anomaly.width, anomaly.height)) {
        valid = false;
      }
    } else if (!isEmptySheolActive()) {
      if (Math.hypot(item.x - watcher.x, item.y - watcher.y) < 90) {
        valid = false;
      }
    }
    if (valid) break;
  }
}

function spawnPhantomItem() {
  phantomItem.x = 50 + Math.random() * (canvas.width - 120);
  phantomItem.y = 50 + Math.random() * (canvas.height - 100);
  if (Math.hypot(phantomItem.x - item.x, phantomItem.y - item.y) > 120 &&
      Math.hypot(phantomItem.x - player.x, phantomItem.y - player.y) > 100) {
    phantomItem.active = true;
    phantomItem.timer = 320;
  }
}

function triggerUpsideDown(trueMode = false) {
  stopAllAudio();

  const enterEmptySheol = hasCrownEquipped();
  watcherConsumed = enterEmptySheol;
  const allowPit = trueMode && !enterEmptySheol;

  if (!enterEmptySheol) {
    hauntedBySheolThisRun = true;
  }

  isUpsideDown = true;
  isTrueAbyss = allowPit;
  gameOver = false;
  won = false;
  edenWon = false;
  crownedHarvestWon = false;
  trueWon = false;
  doorBreakWon = false;
  demonKingTriggerTimer = 0;
  stillSheepEyesGathered = 0;
  targetSeals = enterEmptySheol ? 0 : (allowPit ? 9 : 6);
  shakeTime = enterEmptySheol ? 18 : (allowPit ? 75 : 50);
  glitchTearTimer = enterEmptySheol ? 2 : 6;
  watcherStunTimer = enterEmptySheol ? 0 : 45;
  watcherLungeTimer = 0;
  watcherLungeCooldown = 1.4;
  watcherLungeSurge = 1.0;
  score = 0;
  eyesCollected = 0;
  playerStillTimer = performance.now();
  lastPlayerX = 60;
  lastPlayerY = 200;
  isWhispering = false;
  setWhisperShake(false);
  isWatcherFleeing = false;
  fleeGraceTimer = 0;
  watcherJukeTimer = 0;
  watcherJukeOffset = 1.0;
  watcherTrail = [];
  subliminalGlyphs = [];
  phantomItem.active = false;

  doorCinematicPlayed = false;
  doorCinematicActive = false;
  doorCinematicTimer = 0;
  sheepChoiceReady = false;
  sheepThoughtCooldown = 0;
  sheepThoughtIndex = 0;
  sheolSheep.x = 55;
  sheolSheep.y = 200;
  sheolSheep.active = false;
  sheolSheep.entering = false;
  sheolSheep.fleeing = false;
  sheolSheep.eyesGathered = 0;
  sheolSheep.hesitateTimer = 0;
  sheolSheep.jukeTimer = 0;
  sheolSheep.jukeOffset = 1.0;
  sheolSheep.trail = [];
  sheepEyeTarget.active = false;

  player.x = 60;
  player.y = 200;
  watcher.x = 540;
  watcher.y = 200;
  watcher.baseSpeed = allowPit ? 350 : 330;
  
  realmText.innerText = enterEmptySheol
    ? "REALM: EMPTY SHEOL"
    : (allowPit ? "REALM: ABADDON // THE PIT" : "REALM: SHEOL // THE ABYSS");
  realmText.style.color = "#ff2a2a";
  scoreTextTop.innerText = enterEmptySheol ? "EMPTY SHEOL" : `SEALS BROKEN: ${eyesCollected}`;
  scoreTextBottom.innerText = enterEmptySheol ? "" : `/ ${targetSeals}`;
  scoreTextTop.style.color = "#ff2a2a";
  
  loreBox.style.background = "#1a0505";
  loreBox.style.borderLeft = "4px solid #ff0000";
  loreBox.style.color = "#ff9999";
  setLore(enterEmptySheol
    ? "THE DARKNESS ANSWERS TO YOUR CROWN NOW. A THRESHOLD PULSES IN THE EAST."
    : (allowPit
      ? "YOU CONSUMED THE CORE OF KNOWLEDGE. THE ABYSS KNOWS YOUR NAME."
      : "YOU TOUCHED THE FORBIDDEN ROOT. THE SKY HAS ROLLED UP LIKE A SCROLL."));

  if (!enterEmptySheol) {
    playRealmEntrySound(allowPit);
    spawnItem();
  }
}

function handleWiseTreeTouch() {
  wiseTreeTouches++;
  clearMovementKeys();

  setWhisperShake(false);
  loreBox.style.color = "#e0e0e0";
  loreBox.style.fontStyle = "normal";

  if (cipherUnwound || badges.cipherDecoded) {
    cipherUnwound = true;
    loreBox.style.color = "#ffd700";
    setLore("\"THE SHEEP CAME ALIVE — The written part refused the circle, and the grove remembers you in golden light.\"");
    return;
  }

  if (wiseTreeTouches === 1) {
    setLore("\"Eight stones anchor the roots of this grove, though six branches cast the shadow below.\"");
  } else if (wiseTreeTouches === 2) {
    setLore("\"The dark speaks in an unbroken chain—only twin hollow knots mark where one breath ends and the next begins.\"");
  } else if (wiseTreeTouches === 3) {
    setLore("\"Each whisper speaks of a shadow outside itself—do not mistake what the sentence names for what woke up.\"");
  } else {
    wiseTreeRiddleHeard = true;
    setLore(`"${WISE_TREE_RIDDLE}"`);
    openRiddleModal();
  }
}

function handleAnomalyTouch() {
  forbiddenTouches++;
  shakeTime = 12;

  const dx = (player.x + player.size / 2) - (anomaly.x + anomaly.width / 2);
  const dy = (player.y + player.size / 2) - (anomaly.y + anomaly.height / 2);
  const dist = Math.hypot(dx, dy) || 1;
  player.x += (dx / dist) * 24;
  player.y += (dy / dist) * 24;

  setWhisperShake(false);
  loreBox.style.color = "#e0e0e0";
  loreBox.style.fontStyle = "normal";

  if (forbiddenTouches === 1) {
    setLore("The bark of this particular tree is unnaturally cold to the touch...");
  } else if (forbiddenTouches === 2) {
    setLore("A drop of black sap leaks from the grain. Something feels wrong.");
  } else if (forbiddenTouches === 3) {
    setLore("You hear faint whispers echoing up through the roots... Turn back.");
  } else if (forbiddenTouches >= 4) {
    triggerUpsideDown(false);
  }
}

function respawnAfterRunEnd() {
  stopAllAudio();
  clearMovementKeys();
  if (riddleModalOpen) closeRiddleModal();

  isUpsideDown = false;
  isTrueAbyss = false;
  gameOver = false;
  won = false;
  edenWon = false;
  crownedHarvestWon = false;
  trueWon = false;
  doorBreakWon = false;
  watcherConsumed = hasCrownEquipped();
  cheatedThisRun = false;
  diedToWatcherThisRun = false;
  demonKingTriggerTimer = 0;
  demonKingAnnouncedThisRun = false;
  stillSheepEyesGathered = 0;
  score = 0;
  eyesCollected = 0;
  targetSeals = 6;
  forbiddenTouches = 0;
  shakeTime = 0;
  flickerFrames = 0;
  watcherStunTimer = 0;
  flickerCooldown = 0;
  hasFlickeredBefore = false;
  isWatcherFleeing = false;
  fleeGraceTimer = 0;
  watcherLungeTimer = 0;
  watcherLungeCooldown = 1.6;
  watcherLungeSurge = 1.0;
  lullSilenceTimer = 0;
  lullCooldown = 6.0;
  glitchTearTimer = 0;
  doorCinematicPlayed = false;
  doorCinematicActive = false;
  doorCinematicTimer = 0;
  sheepChoiceReady = false;
  sheepThoughtCooldown = 0;
  sheepThoughtIndex = 0;
  sheolSheep.x = 55;
  sheolSheep.y = 200;
  sheolSheep.active = false;
  sheolSheep.entering = false;
  sheolSheep.fleeing = false;
  sheolSheep.eyesGathered = 0;
  sheolSheep.hesitateTimer = 0;
  sheolSheep.jukeTimer = 0;
  sheolSheep.jukeOffset = 1.0;
  sheolSheep.trail = [];
  sheepEyeTarget.active = false;
  watcherJukeTimer = 0;
  watcherJukeOffset = 1.0;
  watcherTrail = [];
  subliminalGlyphs = [];
  playerStillTimer = performance.now();
  isWhispering = false;
  setWhisperShake(false);
  phantomItem.active = false;
  player.x = 50;
  player.y = 200;
  lastPlayerX = 50;
  lastPlayerY = 200;
  watcher.baseSpeed = 330;
  
  canvas.style.borderColor = "#333";
  canvas.style.boxShadow = "0 0 20px rgba(0,0,0,0.8)";

  checkForbiddenFruitSpawn();
  applyCodexHarvestTint();
  
  const rot = getEdenRotLevel();
  realmText.innerText = rot > 0 ? "REALM: CORRUPTED GROVE" : (hauntedBySheolThisRun ? "REALM: PALE EDEN" : "REALM: EDEN'S GROVE");
  realmText.style.color = rot > 0.45 ? "#d4a373" : (hauntedBySheolThisRun ? "#c5e1a5" : "#a8e6cf");
  scoreTextTop.innerText = `FRUITS GATHERED: ${score}`;
  scoreTextBottom.innerText = `/ 20`;
  scoreTextTop.style.color = "#ffffff";
  
  loreBox.style.background = rot > 0.45 ? "#1c1614" : (hauntedBySheolThisRun ? "#14191c" : "#161a23");
  loreBox.style.borderLeft = rot > 0.45 ? "4px solid #8d6e63" : (hauntedBySheolThisRun ? "4px solid #78909c" : "4px solid #558b2f");
  loreBox.style.color = demonKingTriggerTimer > 0 ? "#ffd700" : "#e0e0e0";
  loreBox.style.fontStyle = "normal";
  if (demonKingTriggerTimer <= 0 && !forbiddenFruit.active && rot === 0) {
    if (hauntedBySheolThisRun) {
      setLore("You returned from the dark, yet the shadows between the trees feel thinner—and colder.");
    } else {
      setLore(loopFate.brokeLoop
        ? "The rings are gone. The grove stands quiet—uncorrupted, unscripted, and still."
        : '"The Lord is my shepherd; I shall not want. He maketh me to lie down in green pastures..."');
    }
  }
  
  updateSigilHUD();
  spawnItem();
}

function resetGame() {
  hauntedBySheolThisRun = false;
  clearRecordedWhispers();
  respawnAfterRunEnd();
}

function checkCollision(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

function drawTree(x, y, style = "round", rot = 0, isWise = false) {
  const luminous = Boolean(isWise && (cipherUnwound || badges.cipherDecoded));
  const paleHaunt = !isUpsideDown && hauntedBySheolThisRun && rot < 0.2 && !luminous ? 0.28 : 0;

  ctx.fillStyle = lerpColor("#2e1c0c", "#1a1412", Math.max(rot, paleHaunt));
  ctx.fillRect(x + 16, y + 22, 13, 20);

  if (luminous) {
    const pulse = (Math.sin(glitchTimer * 0.08) + 1) / 2;
    ctx.fillStyle = `rgba(255, 215, 0, ${0.18 + pulse * 0.14})`;
    ctx.beginPath();
    ctx.arc(x + 22.5, y + 16, 26 + pulse * 3, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.fillStyle = luminous
    ? lerpColor("#d4a017", "#f0c45a", 0.55)
    : lerpColor("#1b4d1b", "#2a3b34", Math.max(rot, paleHaunt));
  if (style === "boxy") {
    ctx.fillRect(x + 5, y + 5, 35, 22);
  } else {
    ctx.beginPath();
    ctx.arc(x + 22.5, y + 16, 19, 0, Math.PI * 2);
    ctx.fill();
  }

  if (luminous) {
    ctx.strokeStyle = "#ffd700";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.arc(x + 22.5, y + 16, 21, 0, Math.PI * 2);
    ctx.stroke();
  } else if (rot > 0.35 || paleHaunt > 0) {
    ctx.strokeStyle = `rgba(20, 10, 10, ${rot > 0.35 ? (rot - 0.3) * 1.2 : 0.22})`;
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(x + 22, y + 22);
    ctx.lineTo(x + 14, y + 10);
    ctx.moveTo(x + 23, y + 22);
    ctx.lineTo(x + 31, y + 12);
    ctx.stroke();
  }
}

function drawWiseTreeShockwave() {
  if (!wiseTreeShockwave) return;
  const cx = wiseTree.x + wiseTree.width / 2;
  const cy = wiseTree.y + wiseTree.height / 2;

  ctx.save();
  ctx.strokeStyle = `rgba(255, 215, 0, ${wiseTreeShockwave.alpha.toFixed(2)})`;
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.arc(cx, cy, wiseTreeShockwave.radius, 0, Math.PI * 2);
  ctx.stroke();

  ctx.strokeStyle = `rgba(255, 248, 200, ${(wiseTreeShockwave.alpha * 0.55).toFixed(2)})`;
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.arc(cx, cy, Math.max(8, wiseTreeShockwave.radius * 0.72), 0, Math.PI * 2);
  ctx.stroke();
  ctx.restore();
}

function drawGlitchTearOverlay() {
  if (glitchTearTimer <= 0) return;
  ctx.save();
  for (let i = 0; i < 4; i++) {
    const sy = Math.random() * canvas.height;
    const sh = 2 + Math.random() * 5;
    const shift = (Math.random() - 0.5) * 24;
    ctx.fillStyle = i % 2 === 0 ? "rgba(255, 23, 68, 0.16)" : "rgba(255, 255, 255, 0.08)";
    ctx.fillRect(Math.max(0, shift), sy, canvas.width, sh);
  }
  ctx.restore();
}

function drawPlayerWatcherRings(px, py, psize) {
  if (!hasCrownEquipped()) return;

  ctx.save();
  ctx.translate(px + psize / 2, py + psize / 2);
  ctx.rotate(glitchTimer * 0.12);

  ctx.strokeStyle = "#ff1744";
  ctx.lineWidth = 2;
  ctx.strokeRect(-18, -18, 36, 36);
  ctx.rotate(Math.PI / 4);
  ctx.strokeRect(-18, -18, 36, 36);

  ctx.restore();
}

function drawDemonKingSideCallout() {
  if (demonKingTriggerTimer <= 0 || isUpsideDown || gameOver) return;

  const alpha = Math.min(1, demonKingTriggerTimer / 0.75);
  const px = player.x + player.size / 2;
  const py = player.y + player.size / 2;
  const placeLeft = px > canvas.width - 195;
  const textX = placeLeft ? px - 26 : px + 26;
  const textY = Math.max(24, Math.min(canvas.height - 16, py - 4));

  ctx.save();
  ctx.font = "bold 11px 'Malgun Gothic', 'Apple SD Gothic Neo', 'Courier New', monospace";
  ctx.textAlign = placeLeft ? "right" : "left";
  ctx.fillStyle = `rgba(0, 0, 0, ${(0.72 * alpha).toFixed(2)})`;
  ctx.fillText("모든 길은 결국 저를 통합니다", textX + 1, textY + 1);
  ctx.fillStyle = `rgba(255, 215, 0, ${alpha.toFixed(2)})`;
  ctx.fillText("모든 길은 결국 저를 통합니다", textX, textY);
  ctx.restore();
}

function drawSheolDoor() {
  if (!isEmptySheolActive()) return;

  const pulse = (Math.sin(glitchTimer * 0.08) + 1) / 2;
  const cx = sheolDoor.x + sheolDoor.width / 2;
  const cy = sheolDoor.y + sheolDoor.height / 2;

  ctx.save();

  ctx.strokeStyle = `rgba(255, 82, 82, ${0.22 + pulse * 0.3})`;
  ctx.lineWidth = 1.5;
  ctx.strokeRect(sheolDoor.x - 5, sheolDoor.y - 5, sheolDoor.width + 10, sheolDoor.height + 10);

  ctx.fillStyle = "#120305";
  ctx.fillRect(sheolDoor.x, sheolDoor.y, sheolDoor.width, sheolDoor.height);

  ctx.strokeStyle = "#ff8a80";
  ctx.lineWidth = 2;
  ctx.strokeRect(sheolDoor.x, sheolDoor.y, sheolDoor.width, sheolDoor.height);

  ctx.strokeStyle = `rgba(255, 255, 255, ${0.45 + pulse * 0.45})`;
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(cx, sheolDoor.y + 8);
  ctx.lineTo(cx, sheolDoor.y + sheolDoor.height - 8);
  ctx.stroke();

  ctx.translate(cx, cy);
  ctx.rotate(glitchTimer * 0.04);
  ctx.strokeStyle = "#ffffff";
  ctx.lineWidth = 1.5;
  ctx.strokeRect(-6, -6, 12, 12);

  ctx.restore();
}

function drawSheolSheep() {
  if (!isEmptySheolActive() || !sheolSheep.active) return;

  for (const t of sheolSheep.trail) {
    ctx.save();
    ctx.fillStyle = `rgba(255, 255, 255, ${(t.life / 8) * 0.25})`;
    ctx.fillRect(t.x, t.y, sheolSheep.size, sheolSheep.size);
    ctx.restore();
  }

  if (sheepEyeTarget.active) {
    const ex = sheepEyeTarget.x + sheepEyeTarget.size / 2;
    const ey = sheepEyeTarget.y + sheepEyeTarget.size / 2;
    const pulse = (Math.sin(glitchTimer * 0.14) + 1) / 2;

    ctx.save();
    ctx.strokeStyle = `rgba(255, 23, 68, ${0.25 + pulse * 0.35})`;
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.arc(ex, ey, 13 + pulse * 3, 0, Math.PI * 2);
    ctx.stroke();

    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.ellipse(ex, ey, 10, 6, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ff0000";
    ctx.beginPath();
    ctx.arc(ex, ey, 3.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  ctx.save();
  ctx.fillStyle = sheolSheep.fleeing ? "rgba(255, 82, 82, 0.22)" : "rgba(255, 255, 255, 0.14)";
  ctx.beginPath();
  ctx.arc(sheolSheep.x + sheolSheep.size / 2, sheolSheep.y + sheolSheep.size / 2, 16, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "#ffffff";
  ctx.fillRect(sheolSheep.x, sheolSheep.y, sheolSheep.size, sheolSheep.size);

  ctx.fillStyle = "#000000";
  ctx.fillRect(sheolSheep.x + 11, sheolSheep.y + 5, 3, 3);
  ctx.restore();
}

function updateSanityBorder() {
  if (!isUpsideDown || gameOver) {
    syncRealmBackgroundLayers(false, false, 0);
    if (!gameOver) {
      const rot = getEdenRotLevel();
      canvas.style.borderColor = rot > 0.4 ? "#4a3228" : (hauntedBySheolThisRun ? "#2b3942" : "#333");
      canvas.style.boxShadow = rot > 0.4
        ? "0 0 20px rgba(60, 15, 15, 0.65)"
        : (hauntedBySheolThisRun ? "0 0 18px rgba(10, 20, 30, 0.75)" : "0 0 20px rgba(0,0,0,0.8)");
    }
    return;
  }

  if (isEmptySheolActive()) {
    syncRealmBackgroundLayers(false, false, 0);
    const pulse = (Math.sin(glitchTimer * 0.08) + 1) / 2;
    canvas.style.borderColor = `rgba(185, 20, 20, ${0.65 + pulse * 0.25})`;
    canvas.style.boxShadow = `0 0 ${18 + pulse * 10}px rgba(175, 0, 0, ${(0.35 + pulse * 0.2).toFixed(2)})`;
    return;
  }

  const dist = Math.hypot(player.x - watcher.x, player.y - watcher.y);
  const proximity = Math.max(0, Math.min(1, 1 - (dist - 30) / 320));
  const pulse = (Math.sin(glitchTimer * ((isWatcherFleeing ? 0.3 : 0.08) + proximity * 0.25)) + 1) / 2;

  updateAmbientSoundscape(proximity, isUpsideDown, isTrueAbyss);

  const now = performance.now();
  const heartbeatInterval = isWatcherFleeing ? 520 : Math.max(260, 820 - proximity * 540);
  if ((isWatcherFleeing || proximity > 0.32) && now - lastHeartbeatTime > heartbeatInterval) {
    playHeartbeat(isWatcherFleeing ? 1.1 : 0.75 + proximity * 0.55);
    lastHeartbeatTime = now;
  }

  const alpha = (0.15 + proximity * 0.75) * (0.6 + pulse * 0.4);
  const spread = Math.round(12 + proximity * 35 + pulse * 10);
  const red = Math.round(120 + proximity * 135);

  canvas.style.borderColor = `rgba(${red}, 15, 15, ${0.5 + proximity * 0.5})`;
  canvas.style.boxShadow = `0 0 ${spread}px rgba(${red}, 0, 0, ${alpha.toFixed(2)})`;
}

function updateEmptySheolCinematic(dt) {
  if (!isEmptySheolActive() || gameOver) return;

  if (sheepThoughtCooldown > 0) {
    sheepThoughtCooldown = Math.max(0, sheepThoughtCooldown - dt);
  }

  const distToDoor = Math.hypot(
    (player.x + player.size / 2) - (sheolDoor.x + sheolDoor.width / 2),
    (player.y + player.size / 2) - (sheolDoor.y + sheolDoor.height / 2)
  );

  if (!doorCinematicPlayed && !doorCinematicActive && !sheepChoiceReady && distToDoor < 90) {
    doorCinematicPlayed = true;
    doorCinematicActive = true;
    doorCinematicTimer = 1.65;
    stillSheepEyesGathered = 0;
    sheolSheep.active = true;
    sheolSheep.entering = true;
    sheolSheep.fleeing = false;
    sheolSheep.eyesGathered = 0;
    sheolSheep.hesitateTimer = 0.15;
    sheolSheep.jukeTimer = 0;
    sheolSheep.jukeOffset = 1.0;
    sheolSheep.trail = [];
    sheolSheep.x = 55;
    sheolSheep.y = 200;
    spawnSheepEyeInArena();
    setLore("A sudden stillness holds you near the threshold. A sheep enters and darts toward the watching sigils...");
  }

  if (sheolSheep.active) {
    if (!sheepEyeTarget.active) {
      spawnSheepEyeInArena();
    }

    const playerCenterX = player.x + player.size / 2;
    const playerCenterY = player.y + player.size / 2;
    const sheepCenterX = sheolSheep.x + sheolSheep.size / 2;
    const sheepCenterY = sheolSheep.y + sheolSheep.size / 2;

    const dxToPlayer = playerCenterX - sheepCenterX;
    const dyToPlayer = playerCenterY - sheepCenterY;
    const distPlayerToSheep = Math.hypot(dxToPlayer, dyToPlayer) || 1;

    const evadeRadius = 135;
    const closeEvasion = sheepChoiceReady && distPlayerToSheep < evadeRadius;
    sheolSheep.fleeing = closeEvasion;

    const targetX = sheepEyeTarget.x + sheepEyeTarget.size / 2;
    const targetY = sheepEyeTarget.y + sheepEyeTarget.size / 2;
    const dxEye = targetX - sheepCenterX;
    const dyEye = targetY - sheepCenterY;
    const distEye = Math.hypot(dxEye, dyEye) || 1;

    if (sheolSheep.hesitateTimer > 0 && !closeEvasion) {
      sheolSheep.hesitateTimer -= dt;
    } else {
      let dirX = dxEye / distEye;
      let dirY = dyEye / distEye;

      if (closeEvasion) {
        sheolSheep.jukeTimer -= dt;
        if (sheolSheep.jukeTimer <= 0) {
          sheolSheep.jukeTimer = 0.18 + Math.random() * 0.18;
          const sign = Math.random() < 0.5 ? 1 : -1;
          sheolSheep.jukeOffset = sign * (1.1 + Math.random() * 1.1);
        }

        const urgency = Math.min(1, (evadeRadius - distPlayerToSheep) / evadeRadius);
        const awayX = -(dxToPlayer / distPlayerToSheep);
        const awayY = -(dyToPlayer / distPlayerToSheep);
        const perpX = -awayY * sheolSheep.jukeOffset;
        const perpY = awayX * sheolSheep.jukeOffset;

        dirX = (dxEye / distEye) * (0.45 * (1 - urgency)) + awayX * (0.85 + urgency * 0.45) + perpX * 0.65;
        dirY = (dyEye / distEye) * (0.45 * (1 - urgency)) + awayY * (0.85 + urgency * 0.45) + perpY * 0.65;
      }

      const doorCenterX = sheolDoor.x + sheolDoor.width / 2;
      const doorCenterY = sheolDoor.y + sheolDoor.height / 2;
      const dxDoor = sheepCenterX - doorCenterX;
      const dyDoor = sheepCenterY - doorCenterY;
      const distDoor = Math.hypot(dxDoor, dyDoor) || 1;
      if (isNearSheolDoor(sheepCenterX, sheepCenterY, DOOR_SAFE_MARGIN_X + 10, DOOR_SAFE_MARGIN_Y + 10)) {
        dirX += (dxDoor / distDoor) * 2.4;
        dirY += (dyDoor / distDoor) * 2.4;
      }

      if (sheolSheep.x < 35) dirX += 1.1;
      if (sheolSheep.x > sheolDoor.x - DOOR_SAFE_MARGIN_X - 16) dirX -= 1.5;
      if (sheolSheep.y < 35) dirY += 1.1;
      if (sheolSheep.y > canvas.height - 55) dirY -= 1.1;

      const norm = Math.hypot(dirX, dirY) || 1;
      const moveSpeed = closeEvasion ? 375 : (doorCinematicActive ? 320 : player.speed * 0.95);
      const step = Math.min(moveSpeed * dt, !closeEvasion ? distEye : moveSpeed * dt);

      sheolSheep.x += (dirX / norm) * step;
      sheolSheep.y += (dirY / norm) * step;

      sheolSheep.x = Math.max(15, Math.min(sheolDoor.x - DOOR_SAFE_MARGIN_X - 8, sheolSheep.x));
      sheolSheep.y = Math.max(15, Math.min(canvas.height - 36, sheolSheep.y));

      if (closeEvasion) {
        sheolSheep.trail.push({ x: sheolSheep.x, y: sheolSheep.y, life: 8 });
        if (sheolSheep.trail.length > 5) sheolSheep.trail.shift();
      }

      if (checkCollision(
        sheolSheep.x, sheolSheep.y, sheolSheep.size, sheolSheep.size,
        sheepEyeTarget.x - 4, sheepEyeTarget.y - 4, sheepEyeTarget.size + 8, sheepEyeTarget.size + 8
      )) {
        sheolSheep.eyesGathered++;
        sheolSheep.hesitateTimer = 0.18;
        playAbyssCollectSound();
        spawnSheepEyeInArena();

        if (sheepChoiceReady) {
          stillSheepEyesGathered++;
          if (stillSheepEyesGathered >= 10 && !cheatedThisRun) {
            unlockBadge("shepherdsVigil");
          }

          if (sheepThoughtCooldown <= 0) {
            const sheepDecisionThoughts = [
              "Every sigil it swallows pulls the old wheel tighter—if I catch it, the watch endures and nothing dies unremembered... yet the eastern door hums like an unmade promise.",
              "To hold the sheep is to keep a name etched into the ash and command the dark; to cross the threshold is to unmake the throne and step where no memory follows.",
              "The sheep gathers what once kept me awake—if I claim it, the vigil has meaning and I remain its sovereign, though the door offers quiet beyond every turning.",
              "How strange to stand torn between keeping a crown that keeps the world breathing, or letting the dark go cold so the loop can finally end."
            ];
            setLore(sheepDecisionThoughts[sheepThoughtIndex % sheepDecisionThoughts.length]);
            sheepThoughtIndex++;
            sheepThoughtCooldown = 6.5;
          }
        }
      }
    }
  }

  for (let i = sheolSheep.trail.length - 1; i >= 0; i--) {
    sheolSheep.trail[i].life--;
    if (sheolSheep.trail[i].life <= 0) sheolSheep.trail.splice(i, 1);
  }

  if (doorCinematicActive) {
    doorCinematicTimer -= dt;
    if (doorCinematicTimer <= 0) {
      doorCinematicActive = false;
      sheolSheep.entering = false;
      sheepChoiceReady = true;
      stillSheepEyesGathered = 0;
      sheepThoughtCooldown = 4.5;
      setLore("YOUR LIMBS RELEASE. THE SHEEP HUNTS THE SIGILS WHILE THE THRESHOLD STANDS OPEN.");
    }
    return;
  }

  if (sheepChoiceReady && sheolSheep.active) {
    if (checkCollision(
      player.x, player.y, player.size, player.size,
      sheolSheep.x, sheolSheep.y, sheolSheep.size, sheolSheep.size
    )) {
      saveEnding("trueEnd");
      saveLoopFate("keptLoop");
      playTrueEndingSound();
      resetAfterTrueEndingChoice();
      return;
    }
  }

  if (checkCollision(
    player.x, player.y, player.size, player.size,
    sheolDoor.x, sheolDoor.y, sheolDoor.width, sheolDoor.height
  )) {
    saveEnding("trueEnd");
    saveLoopFate("brokeLoop");
    playDoorStepSound();
    gameOver = true;
    doorBreakWon = true;
    shakeTime = 0;
    setLore("THRESHOLD CROSSED — 'The crown dissolves into static. Beyond the door, no script remains.'");
  }
}

function update(dt) {
  if (consoleOpen || codexOpen || riddleModalOpen) {
    stopAllAudio();
    return;
  }

  updateHorrorAtmosphere(dt);

  if (wiseTreeShockwave) {
    wiseTreeShockwave.radius += 280 * dt;
    wiseTreeShockwave.alpha -= 0.78 * dt;
    if (wiseTreeShockwave.alpha <= 0) {
      wiseTreeShockwave = null;
    }
  }

  if (!isUpsideDown) {
    updateAmbientSoundscape(0, false, false);
    updateSanityBorder();
    evaluateCorruptedEdenDemonKing();
  }

  if (demonKingTriggerTimer > 0) {
    demonKingTriggerTimer = Math.max(0, demonKingTriggerTimer - dt);
    if (demonKingTriggerTimer === 0 && !isUpsideDown && !gameOver) {
      loreBox.style.color = "#e0e0e0";
      setLore("You wear the Watcher's rings now. The grass beneath your feet withers at your presence.");
    }
  }

  if (shakeTime > 0) shakeTime -= dt * 60;
  if (flickerFrames > 0) flickerFrames -= dt * 60;
  if (watcherStunTimer > 0) watcherStunTimer -= dt * 60;
  if (flickerCooldown > 0) flickerCooldown -= dt * 60;
  if (fleeGraceTimer > 0) fleeGraceTimer -= dt;
  if (gameOver) {
    stopAllAudio();
    return;
  }

  const emptySheol = isEmptySheolActive();

  if (isUpsideDown && Math.random() < (emptySheol ? 0.035 : 0.05)) {
    const texts = emptySheol
      ? ["0x7FFF", "THRONE_EMPTY", "01..26", "SHEOL", "OLD_NAME"]
      : ["0x7FFF", "IRON_CHAIN", "01..26", "EAST_GATE", "SHEOL"];
    subliminalGlyphs.push({
      text: texts[Math.floor(Math.random() * texts.length)],
      x: Math.random() * (canvas.width - 140),
      y: Math.random() * (canvas.height - 30),
      life: 32
    });
  }
  for (let i = subliminalGlyphs.length - 1; i >= 0; i--) {
    subliminalGlyphs[i].life--;
    if (subliminalGlyphs[i].life <= 0) subliminalGlyphs.splice(i, 1);
  }

  if (!isUpsideDown && !hasCrownEquipped() && score >= 8 && flickerFrames <= 0 && flickerCooldown <= 0) {
    if (Math.random() < 0.035 * dt) {
      if (!hasFlickeredBefore) {
        flickerFrames = 2;
        hasFlickeredBefore = true;
      } else {
        flickerFrames = Math.floor(Math.random() * 12) + 1;
      }
      flickerCooldown = Math.floor(Math.random() * 360) + 240;
      playFlickerSound();
      triggerGlitchSnap(3, "none");
    }
  }

  let touchedWiseTreeThisFrame = false;
  let touchedAnomalyThisFrame = false;
  let moveDistance = player.speed * dt;

  if (!doorCinematicActive) {
    let nextX = player.x;
    if (keys["a"] || keys["arrowleft"]) nextX -= moveDistance;
    if (keys["d"] || keys["arrowright"]) nextX += moveDistance;
    nextX = Math.max(0, Math.min(canvas.width - player.size, nextX));
    
    let collidedX = false;
    if (!isUpsideDown) {
      for (const tree of forestTrees) {
        if (checkCollision(nextX, player.y, player.size, player.size, tree.x, tree.y, tree.width, tree.height)) {
          collidedX = true;
          break;
        }
      }
      if (checkCollision(nextX, player.y, player.size, player.size, wiseTree.x, wiseTree.y, wiseTree.width, wiseTree.height)) {
        collidedX = true;
        touchedWiseTreeThisFrame = true;
      }
      if (checkCollision(nextX, player.y, player.size, player.size, anomaly.x, anomaly.y, anomaly.width, anomaly.height)) {
        collidedX = true;
        touchedAnomalyThisFrame = true;
      }
    }
    if (!collidedX) {
      player.x = nextX;
    }

    let nextY = player.y;
    if (keys["w"] || keys["arrowup"]) nextY -= moveDistance;
    if (keys["s"] || keys["arrowdown"]) nextY += moveDistance;
    nextY = Math.max(0, Math.min(canvas.height - player.size, nextY));
    
    let collidedY = false;
    if (!isUpsideDown) {
      for (const tree of forestTrees) {
        if (checkCollision(player.x, nextY, player.size, player.size, tree.x, tree.y, tree.width, tree.height)) {
          collidedY = true;
          break;
        }
      }
      if (checkCollision(player.x, nextY, player.size, player.size, wiseTree.x, wiseTree.y, wiseTree.width, wiseTree.height)) {
        collidedY = true;
        touchedWiseTreeThisFrame = true;
      }
      if (checkCollision(player.x, nextY, player.size, player.size, anomaly.x, anomaly.y, anomaly.width, anomaly.height)) {
        collidedY = true;
        touchedAnomalyThisFrame = true;
      }
    }
    if (!collidedY) {
      player.y = nextY;
    }
  }

  const didMove = (Math.abs(player.x - lastPlayerX) > 0.1 || Math.abs(player.y - lastPlayerY) > 0.1);
  if (didMove) {
    playerStillTimer = performance.now();
    lastPlayerX = player.x;
    lastPlayerY = player.y;
    stillSheepEyesGathered = 0;
    if (isWhispering) {
      isWhispering = false;
      setWhisperShake(false);
      loreBox.style.color = isUpsideDown ? "#ff9999" : (demonKingTriggerTimer > 0 ? "#ffd700" : "#e0e0e0");
      loreBox.style.fontStyle = "normal";
      loreBox.innerText = savedLoreText;
    }
  } else if (!isUpsideDown && !doorCinematicActive && !emptySheol) {
    const idleThreshold = hauntedBySheolThisRun ? 6500 : 10000;
    if (!isWhispering && (performance.now() - playerStillTimer > idleThreshold)) {
      isWhispering = true;
      setWhisperShake(false);
      loreBox.style.color = "#ff5252";
      loreBox.style.fontStyle = "italic";
      const pool = hauntedBySheolThisRun ? hauntedEdenWhispers : edenWhispers;
      loreBox.innerText = pool[Math.floor(Math.random() * pool.length)];
      playWhisperCue(0.8);
    }
  }

  if (!isUpsideDown && touchedWiseTreeThisFrame) {
    handleWiseTreeTouch();
    if (riddleModalOpen) return;
  }

  if (!isUpsideDown && touchedAnomalyThisFrame) {
    handleAnomalyTouch();
  }

  if (!isUpsideDown && forbiddenFruit.active) {
    if (checkCollision(player.x, player.y, player.size, player.size, forbiddenFruit.x, forbiddenFruit.y, forbiddenFruit.size, forbiddenFruit.size)) {
      forbiddenFruit.active = false;
      triggerUpsideDown(true);
      return;
    }
  }

  if (emptySheol) {
    updateEmptySheolCinematic(dt);
    updateSanityBorder();
    glitchTimer += dt * 60;
    return;
  }

  if (!isWatcherFleeing && checkCollision(player.x, player.y, player.size, player.size, item.x, item.y, item.size, item.size)) {
    if (!isUpsideDown) {
      playEdenCollectSound();
      score++;
      scoreTextTop.innerText = `FRUITS GATHERED: ${score}`;

      if (score === 5) {
        setLore(loopFate.brokeLoop
          ? "The grove is quiet beneath an open sky. Nothing stalks between the trees."
          : (hasCrownEquipped()
            ? "The golden fruits taste like static now. The grove recognizes its usurper."
            : "Deep in the woods, the shadows grow long. Something feels different near the eastern edge."));
      } else if (score === 12) {
        setLore(loopFate.brokeLoop
          ? "Every leaf settles without haste. The old harvest no longer binds you."
          : (hasCrownEquipped()
            ? "Even the eastern tree trembles when the Watcher's rings pass by."
            : "You remain faithful to the harvest, ignoring the strange pull from the east."));
      }
      
      if (score >= 20) {
        gameOver = true;
        stopAllAudio();
        if (hasCrownEquipped()) {
          crownedHarvestWon = true;
          saveEnding("crownedHarvest");
          setLore("THE CROWNED HARVEST — 'Twenty fruits taken beneath crimson rings. Even a dying garden remembers its first seed.'");
        } else {
          edenWon = true;
          saveEnding("eden");
          setLore(loopFate.brokeLoop
            ? "A QUIET HARVEST — 'You gathered the fruit in a world no longer bound to a script.'"
            : "MATTHEW 25:21 — 'Well done, good and faithful servant. Enter into the joy of your master.'");
        }
      } else {
        spawnItem();
      }
    } else {
      if (isTrueAbyss) {
        playPitCollectSound();
      } else {
        playAbyssCollectSound();
      }

      eyesCollected++;
      recordSealCollected(isTrueAbyss);
      scoreTextTop.innerText = `SEALS BROKEN: ${eyesCollected}`;
      setWhisperShake(false);
      setLore(getSigilLore(eyesCollected, isTrueAbyss));
      
      watcher.baseSpeed += isTrueAbyss ? 16 : 20;
      watcherStunTimer = 36; 
      shakeTime = 20;
      glitchTearTimer = 2;
      phantomItem.active = false;
      
      if (eyesCollected >= targetSeals) {
        if (isTrueAbyss) {
          if (!isWatcherFleeing) {
            isWatcherFleeing = true;
            fleeGraceTimer = 0.6; 
            watcherStunTimer = 0; 
            watcher.baseSpeed = 240; 
            watcherJukeTimer = 0;
            scoreTextTop.innerText = "CONSUME THE WATCHER";
            scoreTextBottom.innerText = "";
            scoreTextTop.style.color = "#ffffff";
            setLore("THE ROLES ARE REVERSED. HUNT IT DOWN BEFORE IT UNMAKES THE PIT.");
            shakeTime = 40;
          }
        } else {
          gameOver = true;
          won = true;
          stopAllAudio();
          saveEnding("revelation");
          shakeTime = 9999;
        }
      } else {
        spawnItem();
      }
    }
  }

  if (isUpsideDown) {
    if (!isWatcherFleeing) {
      if (!phantomItem.active && eyesCollected >= 1 && Math.random() < 0.12 * dt) {
        spawnPhantomItem();
      }
      if (phantomItem.active) {
        phantomItem.timer -= dt * 60;
        const distToPhantom = Math.hypot((player.x + 10) - (phantomItem.x + 7), (player.y + 10) - (phantomItem.y + 7));
        if (distToPhantom < 42 || phantomItem.timer <= 0) {
          phantomItem.active = false;
          if (distToPhantom < 42) {
            shakeTime = 10;
            setWhisperShake(false);
            setLore("A MIRAGE OF THE PIT. YOUR EYES DECEIVE YOU.");
          }
        }
      }
    }

    const dx = player.x - watcher.x;
    const dy = player.y - watcher.y;
    const dist = Math.hypot(dx, dy);

    if (dist > 0) {
      let dynamicSpeed = watcher.baseSpeed;

      if (isWatcherFleeing) {
        watcherJukeTimer -= dt;
        if (watcherJukeTimer <= 0) {
          watcherJukeTimer = 0.35 + Math.random() * 0.55;
          watcherJukeOffset = (Math.random() < 0.5 ? 1 : -1) * (1.2 + Math.random() * 1.8);
        }

        let fleeX = -(dx / dist);
        let fleeY = -(dy / dist);

        let perpX = -fleeY * watcherJukeOffset;
        let perpY = fleeX * watcherJukeOffset;
        fleeX += perpX * 0.85;
        fleeY += perpY * 0.85;

        if (dist < 160) {
          dynamicSpeed = 480; 
        } else {
          dynamicSpeed = 270;
        }

        if (watcher.x < 70) fleeX += 1.4;
        if (watcher.x > canvas.width - 90) fleeX -= 1.4;
        if (watcher.y < 70) fleeY += 1.4;
        if (watcher.y > canvas.height - 90) fleeY -= 1.4;

        const fleeNorm = Math.hypot(fleeX, fleeY) || 1;
        watcher.x += (fleeX / fleeNorm) * dynamicSpeed * dt;
        watcher.y += (fleeY / fleeNorm) * dynamicSpeed * dt;

        watcher.x = Math.max(15, Math.min(canvas.width - 40, watcher.x));
        watcher.y = Math.max(15, Math.min(canvas.height - 40, watcher.y));

        watcherTrail.push({ x: watcher.x, y: watcher.y, life: 12 });
        if (watcherTrail.length > 8) watcherTrail.shift();
      } else {
        if (watcherLungeTimer > 0) {
          watcherLungeTimer = Math.max(0, watcherLungeTimer - dt);
          if (watcherLungeTimer === 0) {
            watcherLungeSurge = 1.0;
          }
        } else {
          watcherLungeCooldown -= dt;
          if (watcherLungeCooldown <= 0 && watcherStunTimer <= 0) {
            if (Math.random() < 0.45 && dist < 240) {
              watcherLungeTimer = 0.28;
              watcherLungeSurge = 1.48;
              watcherLungeCooldown = 1.8 + Math.random() * 1.4;
              playWatcherRattleCue(0.8);
            } else {
              watcherLungeTimer = 0.16;
              watcherLungeSurge = 0.42;
              watcherLungeCooldown = 1.3 + Math.random() * 1.1;
            }
          }
        }

        if (watcherStunTimer > 0) {
          dynamicSpeed *= 0.25;
        } else {
          const idleBonus = !didMove ? 1.15 : 1.0;
          dynamicSpeed *= watcherLungeSurge * idleBonus;
        }
        watcher.x += (dx / dist) * dynamicSpeed * dt;
        watcher.y += (dy / dist) * dynamicSpeed * dt;
      }
    }

    for (let t of watcherTrail) {
      t.life--;
    }

    if (isWatcherFleeing && fleeGraceTimer <= 0 && checkCollision(
      player.x, player.y, player.size, player.size,
      watcher.x, watcher.y, watcher.size, watcher.size
    )) {
      setWatcherDefeated(true);
      clearLoopFate();
      isWatcherFleeing = false;
      watcherTrail = [];
      playTrueEndingSound();
      gameOver = true;
      trueWon = true;
      shakeTime = 9999;
    }

    const pad = 4;
    if (!isWatcherFleeing && !godMode && checkCollision(
      player.x, player.y, player.size, player.size,
      watcher.x + pad, watcher.y + pad, watcher.size - pad * 2, watcher.size - pad * 2
    )) {
      if (isTrueAbyss) {
        diedToWatcherThisRun = true;
      }
      setWhisperShake(false);
      playDeathSound();
      gameOver = true;
      won = false;
      saveEnding("death");
      shakeTime = 9999;
    }

    updateWatcherProximityLore(performance.now());
    updateSanityBorder();
  }

  glitchTimer += dt * 60;
}

function drawWatcher(wx, wy, wsize, fleeing = false) {
  if (isEmptySheolActive()) return;

  if (fleeing) {
    for (let t of watcherTrail) {
      ctx.save();
      ctx.translate(t.x + wsize / 2, t.y + wsize / 2);
      ctx.strokeStyle = `rgba(255, 23, 68, ${t.life / 15})`;
      ctx.lineWidth = 1.5;
      ctx.strokeRect(-16, -16, 32, 32);
      ctx.restore();
    }
  }

  ctx.save();
  ctx.translate(wx + wsize / 2, wy + wsize / 2);
  const rotSpeed = watcherStunTimer > 0 ? 0.03 : (fleeing ? 0.45 : (watcherLungeSurge > 1.1 ? 0.24 : 0.12));
  ctx.rotate(glitchTimer * rotSpeed);
  
  ctx.strokeStyle = fleeing ? "#ffffff" : (watcherStunTimer > 0 ? "#ff8a80" : "#ff1744");
  ctx.lineWidth = 2;
  ctx.strokeRect(-18, -18, 36, 36);
  ctx.rotate(Math.PI / 4);
  ctx.strokeRect(-18, -18, 36, 36);

  ctx.fillStyle = fleeing ? "#ff1744" : "#ffffff";
  ctx.beginPath();
  ctx.arc(0, 0, 7, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#000000";
  ctx.beginPath();
  ctx.arc(0, 0, 3, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function draw() {
  ctx.save();

  if (shakeTime > 0) {
    const dx = (Math.random() - 0.5) * 14;
    const dy = (Math.random() - 0.5) * 14;
    ctx.translate(dx, dy);
  }

  if (!isUpsideDown) {
    const isFlickering = !hasCrownEquipped() && flickerFrames > 0;
    const rot = getEdenRotLevel();
    const hauntBlend = !isFlickering && hauntedBySheolThisRun && rot < 0.2 ? 0.26 : 0;

    ctx.fillStyle = isFlickering ? "#1c0303" : lerpColor("#558b2f", "#2f3e38", Math.max(rot, hauntBlend));
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    if (!isFlickering && rot > 0.05) {
      const visiblePatches = Math.ceil(edenRotPatches.length * (rot / 0.75));
      for (let i = 0; i < visiblePatches; i++) {
        const p = edenRotPatches[i];
        ctx.fillStyle = `rgba(38, 22, 18, ${0.18 + rot * 0.35})`;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r * (0.6 + rot * 0.6), 0, Math.PI * 2);
        ctx.fill();
      }
    }

    ctx.fillStyle = isFlickering ? "#ff0000" : lerpColor("#fff59d", "#594a3c", rot);
    for (let i = 0; i < 10; i++) {
      ctx.fillRect((i * 59) % 580, (i * 83) % 380, 4, 4);
    }

    if (isFlickering) {
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.ellipse(item.x + 7, item.y + 7, 12, 7, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ff0000";
      ctx.beginPath();
      ctx.arc(item.x + 7, item.y + 7, 4, 0, Math.PI * 2);
      ctx.fill();
      
      ctx.translate((Math.random() - 0.5) * 8, (Math.random() - 0.5) * 8);
    } else {
      ctx.fillStyle = lerpColor("#ffd700", "#c99a2e", rot);
      ctx.beginPath();
      ctx.arc(item.x + 7, item.y + 7, 7, 0, Math.PI * 2);
      ctx.fill();
    }

    if (forbiddenFruit.active) {
      const glow = 5 + Math.sin(glitchTimer * 0.1) * 2;
      ctx.fillStyle = "rgba(255, 23, 68, 0.35)";
      ctx.beginPath();
      ctx.arc(forbiddenFruit.x + 7, forbiddenFruit.y + 7, glow + 5, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#ff1744";
      ctx.beginPath();
      ctx.arc(forbiddenFruit.x + 7, forbiddenFruit.y + 7, 7, 0, Math.PI * 2);
      ctx.fill();
    }

    if (isFlickering && !hasCrownEquipped()) {
      drawWatcher(anomaly.x - 15, anomaly.y - 10, 28);
    }

    drawPlayerWatcherRings(player.x, player.y, player.size);

    ctx.fillStyle = godMode ? "#ffd700" : (isFlickering ? "#b0bec5" : "#ffffff");
    ctx.fillRect(player.x, player.y, player.size, player.size);
    ctx.fillStyle = hasCrownEquipped() ? "#ff1744" : "#000000";
    ctx.fillRect(player.x + 12, player.y + 5, 3, 3);

    drawDemonKingSideCallout();

    drawTree(wiseTree.x, wiseTree.y, wiseTree.style, rot, true);
    drawWiseTreeShockwave();

    for (const tree of forestTrees) {
      drawTree(tree.x, tree.y, tree.style, rot, false);
    }

    drawTree(anomaly.x, anomaly.y, anomaly.style, Math.min(1, rot + 0.25), false);

    if (!isFlickering && hauntedBySheolThisRun && !hasCrownEquipped()) {
      const edgeGrad = ctx.createRadialGradient(
        player.x + 10, player.y + 10, 120,
        player.x + 10, player.y + 10, 340
      );
      edgeGrad.addColorStop(0, "rgba(0, 0, 0, 0)");
      edgeGrad.addColorStop(1, "rgba(8, 12, 16, 0.45)");
      ctx.fillStyle = edgeGrad;
      ctx.fillRect(0, 0, canvas.width, canvas.height);
    }

  } else {
    const emptySheol = isEmptySheolActive();

    ctx.fillStyle = isTrueAbyss ? "#050000" : "#090202";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.strokeStyle = isTrueAbyss ? "#4a0000" : "#2a0808";
    ctx.lineWidth = 2;
    for (let i = 0; i < 8; i++) {
      ctx.beginPath();
      ctx.moveTo(i * 85, 0);
      ctx.lineTo(i * 85 + 15, 60);
      ctx.stroke();
    }

    ctx.font = "10px Courier New";
    ctx.fillStyle = "rgba(255, 0, 0, 0.22)";
    for (let g of subliminalGlyphs) {
      ctx.fillText(g.text, g.x, g.y);
    }

    if (Math.floor(glitchTimer) % 10 < 2) {
      ctx.fillStyle = "rgba(255, 0, 0, 0.08)";
      ctx.fillRect(0, Math.random() * canvas.height, canvas.width, 4);
    }

    if (!emptySheol) {
      if (watcherStunTimer > 28) {
        ctx.fillStyle = "rgba(255, 255, 255, 0.12)";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
      }

      if (!isWatcherFleeing) {
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.ellipse(item.x + 7, item.y + 7, 10, 6, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#ff0000";
        ctx.beginPath();
        ctx.arc(item.x + 7, item.y + 7, 3.5, 0, Math.PI * 2);
        ctx.fill();

        if (phantomItem.active && Math.floor(glitchTimer) % 6 < 4) {
          ctx.fillStyle = "rgba(255, 255, 255, 0.45)";
          ctx.beginPath();
          ctx.ellipse(phantomItem.x + 7, phantomItem.y + 7, 10, 6, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.fillStyle = "rgba(255, 0, 0, 0.55)";
          ctx.beginPath();
          ctx.arc(phantomItem.x + 7, phantomItem.y + 7, 3.5, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    } else {
      drawSheolDoor();
      drawSheolSheep();
    }

    drawPlayerWatcherRings(player.x, player.y, player.size);

    ctx.fillStyle = isWatcherFleeing ? "#ff1744" : (godMode ? "#ffd700" : (doorCinematicActive ? "#ff8a80" : "#b0bec5"));
    ctx.fillRect(player.x, player.y, player.size, player.size);

    if (!emptySheol) {
      drawWatcher(watcher.x, watcher.y, watcher.size, isWatcherFleeing);

      const sealTightening = Math.min(48, eyesCollected * 6);
      const visionRadius = (isWatcherFleeing ? 260 : (isTrueAbyss ? 175 : 210)) - sealTightening;
      const gradient = ctx.createRadialGradient(
        player.x + 10, player.y + 10, 32,
        player.x + 10, player.y + 10, Math.max(105, visionRadius)
      );
      gradient.addColorStop(0, "rgba(0, 0, 0, 0)");
      gradient.addColorStop(1, "rgba(0, 0, 0, 0.96)");
      ctx.fillStyle = gradient;
      ctx.fillRect(0, 0, canvas.width, canvas.height);
    }
  }

  drawGlitchTearOverlay();

  if (gameOver) {
    ctx.textAlign = "center";

    if (doorBreakWon) {
      ctx.fillStyle = "rgba(4, 4, 6, 0.96)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#ffffff";
      ctx.font = "bold 22px Courier New";
      ctx.fillText("BEYOND THE THRESHOLD", canvas.width / 2, 145);
      ctx.fillStyle = "#a8e6cf";
      ctx.font = "13px Courier New";
      ctx.fillText("You stepped through the door and surrendered the crown.", canvas.width / 2, 182);
      ctx.fillStyle = "#888888";
      ctx.font = "12px Courier New";
      ctx.fillText("The cycle is broken. The seals return to sleep.", canvas.width / 2, 206);
      ctx.fillStyle = "#ff8a80";
      ctx.font = "12px Courier New";
      ctx.fillText("Press [R] to awaken in an unbound grove.", canvas.width / 2, 246);
    } else if (crownedHarvestWon) {
      ctx.fillStyle = "rgba(24, 18, 14, 0.94)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#ffd700";
      ctx.font = "bold 20px Courier New";
      ctx.fillText("[THE CROWNED HARVEST // ASHES REMEMBERED]", canvas.width / 2, 145);
      ctx.fillStyle = "#d4a373";
      ctx.font = "12px Courier New";
      ctx.fillText("You gathered every fruit while wearing the Watcher's rings.", canvas.width / 2, 182);
      ctx.fillText("Beneath the rot, the garden's first memory still answered.", canvas.width / 2, 204);
      ctx.fillStyle = "#888888";
      ctx.font = "12px Courier New";
      ctx.fillText("Press [R] to begin a new run.", canvas.width / 2, 245);
    } else if (edenWon) {
      ctx.fillStyle = "rgba(255, 248, 220, 0.90)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#2e7d32";
      ctx.font = "bold 22px Courier New";
      ctx.fillText("THE OBEDIENT SHEPHERD", canvas.width / 2, 150);
      ctx.fillStyle = "#333333";
      ctx.font = "13px Courier New";
      ctx.fillText("You tended the grove in peace and resisted temptation.", canvas.width / 2, 185);
      ctx.fillStyle = "#666666";
      ctx.font = "12px Courier New";
      ctx.fillText(loopFate.brokeLoop ? "Press [R] to begin a new run." : "Press [R] to replay... but something feels off.", canvas.width / 2, 235);
    } else if (trueWon) {
      ctx.fillStyle = "rgba(5, 2, 8, 0.96)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);

      ctx.fillStyle = "rgba(255, 255, 255, 0.04)";
      for (let i = 0; i < 5; i++) {
        ctx.beginPath();
        ctx.arc(canvas.width / 2, canvas.height / 2, 40 + i * 35, 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = "#ff1744";
      ctx.font = "bold 18px Courier New";
      ctx.fillText("[THE EIGHTH DAY // ROOT ACCESS GRANTED]", canvas.width / 2, 130);
      
      ctx.fillStyle = "#a8e6cf";
      ctx.font = "11px Courier New";
      ctx.fillText("memory_addr: 0x7fff5fbff800 -- status: WATCHER CONSUMED", canvas.width / 2, 165);
      ctx.fillText("You wear its crown now. The weight settles over everything.", canvas.width / 2, 195);
      
      ctx.fillStyle = "#888888";
      ctx.font = "12px Courier New";
      ctx.fillText("Press [R] to begin a new run.", canvas.width / 2, 245);
    } else if (won) {
      ctx.fillStyle = "rgba(0, 0, 0, 0.88)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#ff5252";
      ctx.font = "bold 24px Courier New";
      ctx.fillText("BE NOT AFRAID.", canvas.width / 2, 160);
      ctx.fillStyle = "#cccccc";
      ctx.font = "14px Courier New";
      ctx.fillText("You gazed into the Abyss and survived the revelation.", canvas.width / 2, 195);
      ctx.fillText("Press [R] to begin a new run.", canvas.width / 2, 240);
    } else {
      ctx.fillStyle = "rgba(0, 0, 0, 0.88)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#ff0000";
      ctx.font = "bold 26px Courier New";
      ctx.fillText("CAST INTO OUTER DARKNESS", canvas.width / 2, 160);
      ctx.fillStyle = "#aaaaaa";
      ctx.font = "14px Courier New";
      ctx.fillText("Curiosity opened the pit. The Watcher claimed you.", canvas.width / 2, 195);
      ctx.fillText("Press [R] to begin a new run.", canvas.width / 2, 240);
    }
  }

  ctx.restore();
}

let lastTime = performance.now();

function loop(currentTime) {
  let dt = (currentTime - lastTime) / 1000;
  if (dt > 0.1) dt = 0.1;
  lastTime = currentTime;

  update(dt);
  draw();
  requestAnimationFrame(loop);
}

respawnAfterRunEnd();
requestAnimationFrame(loop);
</script>
</body>
</html>
