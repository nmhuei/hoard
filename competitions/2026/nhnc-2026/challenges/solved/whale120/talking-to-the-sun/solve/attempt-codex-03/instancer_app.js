const state = {
  challenges: [],
  instances: [],
  busy: new Set(),
  busyText: new Map(),
  copiedUntil: new Map(),
};

const $ = (selector) => document.querySelector(selector);
const challengeList = $("#challenges");
const instanceList = $("#instances");
const health = $("#health");

function formatDuration(seconds) {
  const minutes = Math.floor(seconds / 60);
  const rest = seconds % 60;
  if (minutes && rest) return `${minutes}m ${rest}s`;
  if (minutes) return `${minutes}m`;
  return `${rest}s`;
}

function remaining(expiresAt) {
  const seconds = Math.max(0, Math.floor((new Date(expiresAt).getTime() - Date.now()) / 1000));
  return formatDuration(seconds);
}

async function api(path, options = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || data.error || `HTTP ${res.status}`);
  }
  return data;
}

function renderChallenges() {
  challengeList.textContent = "";
  if (!state.challenges.length) {
    challengeList.append(empty("No challenges"));
    return;
  }
  const template = $("#challenge-template");
  for (const challenge of state.challenges) {
    const node = template.content.firstElementChild.cloneNode(true);
    node.querySelector("h3").textContent = challenge.name;
    const ports = challenge.ports.map((port) => `${port.label || port.name}:${port.target}`).join(" · ");
    const ttl = formatDuration(challenge.ttl_seconds);
    node.querySelector(".meta").textContent = `${ttl} · ${ports}`;
    const button = node.querySelector(".start");
    const disabled = !challenge.enabled || !challenge.available || state.busy.has(challenge.id);
    button.disabled = disabled;
    button.textContent = state.busyText.get(challenge.id) || "Start";
    button.addEventListener("click", () => startChallenge(challenge.id));
    challengeList.append(node);
  }
}

function renderInstances() {
  instanceList.textContent = "";
  if (!state.instances.length) {
    instanceList.append(empty("No active instances"));
    return;
  }
  const template = $("#instance-template");
  for (const instance of state.instances) {
    const node = template.content.firstElementChild.cloneNode(true);
    node.querySelector("h3").textContent = instance.challenge_name || instance.challenge_id;
    node.querySelector(".meta").textContent = `${instance.status} · expires in ${remaining(instance.expires_at_iso)}`;
    const connections = node.querySelector(".connections");
    for (const connection of instance.connections || []) {
      const item = document.createElement("div");
      item.className = "connection";
      const label = document.createElement("span");
      label.textContent = connection.label || connection.name;
      const value = document.createElement("code");
      value.textContent = connection.value;
      const copy = document.createElement("button");
      copy.type = "button";
      copy.className = "copy-connection";
      copy.textContent = isCopied(connection.value) ? "Copied" : "Copy";
      copy.setAttribute("aria-label", `Copy ${connection.label || connection.name} connection`);
      copy.addEventListener("click", () => copyConnection(connection.value));
      item.append(label, value, copy);
      connections.append(item);
    }
    node.querySelector(".stop").addEventListener("click", () => stopInstance(instance.id));
    instanceList.append(node);
  }
}

function empty(text) {
  const node = document.createElement("div");
  node.className = "empty";
  node.textContent = text;
  return node;
}

function isCopied(value) {
  return (state.copiedUntil.get(value) || 0) > Date.now();
}

async function copyConnection(value) {
  try {
    await writeClipboard(value);
    state.copiedUntil.set(value, Date.now() + 2500);
    health.textContent = "copied connection";
    health.className = "status ok";
    renderInstances();
  } catch (err) {
    alert(`copy failed: ${err.message}`);
  }
}

async function writeClipboard(value) {
  if (navigator.clipboard && window.isSecureContext) {
    await navigator.clipboard.writeText(value);
    return;
  }
  const textarea = document.createElement("textarea");
  textarea.value = value;
  textarea.setAttribute("readonly", "");
  textarea.style.position = "fixed";
  textarea.style.left = "-9999px";
  document.body.append(textarea);
  textarea.select();
  try {
    if (!document.execCommand("copy")) {
      throw new Error("browser rejected copy");
    }
  } finally {
    textarea.remove();
  }
}

async function refresh() {
  try {
    const [healthData, challengesData, instancesData] = await Promise.all([
      api("/api/health"),
      api("/api/challenges"),
      api("/api/instances"),
    ]);
    health.textContent = healthData.ok ? "online" : "offline";
    health.className = healthData.ok ? "status ok" : "status bad";
    state.challenges = challengesData.challenges;
    state.instances = instancesData.instances;
    renderChallenges();
    renderInstances();
  } catch (err) {
    health.textContent = err.message;
    health.className = "status bad";
  }
}

async function startChallenge(challengeId) {
  state.busy.add(challengeId);
  state.busyText.set(challengeId, "PoW");
  renderChallenges();
  try {
    const challenge = await api("/api/pow", {
      method: "POST",
      body: JSON.stringify({ challenge: challengeId }),
    });
    const pow = await solvePow(challenge, (attempts, rate) => {
      const count = attempts >= 1000000 ? `${(attempts / 1000000).toFixed(1)}M` : `${Math.floor(attempts / 1000)}K`;
      state.busyText.set(challengeId, `PoW ${count}`);
      health.textContent = `pow ${count} @ ${Math.floor(rate).toLocaleString()}/s`;
      renderChallenges();
    });
    state.busyText.set(challengeId, "Starting");
    renderChallenges();
    await api("/api/instances", {
      method: "POST",
      body: JSON.stringify({ challenge: challengeId, pow }),
    });
    await refresh();
  } catch (err) {
    alert(err.message);
  } finally {
    state.busy.delete(challengeId);
    state.busyText.delete(challengeId);
    renderChallenges();
  }
}

async function stopInstance(instanceId) {
  try {
    await api(`/api/instances/${encodeURIComponent(instanceId)}`, { method: "DELETE" });
    await refresh();
  } catch (err) {
    alert(err.message);
  }
}

$("#refresh").addEventListener("click", refresh);
setInterval(() => {
  renderInstances();
}, 1000);
setInterval(refresh, 15000);
refresh();

async function solvePow(challenge, onProgress) {
  const token = challenge.token;
  const difficulty = challenge.difficulty_bits;
  let nonce = 0;
  let attempts = 0;
  let batch = 5000;
  let lastUpdate = performance.now();
  const started = lastUpdate;

  while (true) {
    for (let i = 0; i < batch; i += 1) {
      const digest = sha256(`${token}:${nonce}`);
      attempts += 1;
      if (hasLeadingZeroBits(digest, difficulty)) {
        return { token, nonce: String(nonce) };
      }
      nonce += 1;
    }

    const now = performance.now();
    if (now - lastUpdate > 500) {
      const elapsed = Math.max(0.001, (now - started) / 1000);
      onProgress(attempts, attempts / elapsed);
      lastUpdate = now;
    }
    await new Promise((resolve) => setTimeout(resolve, 0));
  }
}

function hasLeadingZeroBits(bytes, bits) {
  const fullBytes = Math.floor(bits / 8);
  for (let i = 0; i < fullBytes; i += 1) {
    if (bytes[i] !== 0) return false;
  }
  const rest = bits % 8;
  if (rest === 0) return true;
  return (bytes[fullBytes] >>> (8 - rest)) === 0;
}

function sha256(input) {
  const K = sha256.K || (sha256.K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
  ]);
  const bytes = [];
  for (let i = 0; i < input.length; i += 1) bytes.push(input.charCodeAt(i) & 0xff);
  const bitLength = bytes.length * 8;
  bytes.push(0x80);
  while ((bytes.length % 64) !== 56) bytes.push(0);
  for (let i = 7; i >= 0; i -= 1) bytes.push((bitLength / (2 ** (i * 8))) & 0xff);

  let h0 = 0x6a09e667;
  let h1 = 0xbb67ae85;
  let h2 = 0x3c6ef372;
  let h3 = 0xa54ff53a;
  let h4 = 0x510e527f;
  let h5 = 0x9b05688c;
  let h6 = 0x1f83d9ab;
  let h7 = 0x5be0cd19;
  const w = new Array(64);

  for (let offset = 0; offset < bytes.length; offset += 64) {
    for (let i = 0; i < 16; i += 1) {
      const j = offset + i * 4;
      w[i] = ((bytes[j] << 24) | (bytes[j + 1] << 16) | (bytes[j + 2] << 8) | bytes[j + 3]) >>> 0;
    }
    for (let i = 16; i < 64; i += 1) {
      const s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      const s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) >>> 0;
    }

    let a = h0;
    let b = h1;
    let c = h2;
    let d = h3;
    let e = h4;
    let f = h5;
    let g = h6;
    let h = h7;

    for (let i = 0; i < 64; i += 1) {
      const s1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const temp1 = (h + s1 + ch + K[i] + w[i]) >>> 0;
      const s0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const temp2 = (s0 + maj) >>> 0;
      h = g;
      g = f;
      f = e;
      e = (d + temp1) >>> 0;
      d = c;
      c = b;
      b = a;
      a = (temp1 + temp2) >>> 0;
    }

    h0 = (h0 + a) >>> 0;
    h1 = (h1 + b) >>> 0;
    h2 = (h2 + c) >>> 0;
    h3 = (h3 + d) >>> 0;
    h4 = (h4 + e) >>> 0;
    h5 = (h5 + f) >>> 0;
    h6 = (h6 + g) >>> 0;
    h7 = (h7 + h) >>> 0;
  }

  const out = new Uint8Array(32);
  writeWord(out, 0, h0);
  writeWord(out, 4, h1);
  writeWord(out, 8, h2);
  writeWord(out, 12, h3);
  writeWord(out, 16, h4);
  writeWord(out, 20, h5);
  writeWord(out, 24, h6);
  writeWord(out, 28, h7);
  return out;
}

function rotr(value, bits) {
  return (value >>> bits) | (value << (32 - bits));
}

function writeWord(out, offset, value) {
  out[offset] = (value >>> 24) & 0xff;
  out[offset + 1] = (value >>> 16) & 0xff;
  out[offset + 2] = (value >>> 8) & 0xff;
  out[offset + 3] = value & 0xff;
}
