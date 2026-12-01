"use strict";

const $ = id => document.getElementById(id);
const base = "http://127.0.0.1:8765";
const labels = {
  queued: "Đang chờ", running: "Đang chạy", done: "Đã xong",
  failed: "Cần xử lý", interrupted: "Bị gián đoạn",
};
let token = "";
let busy = false;
let submitting = false;
let activePreview;
let queueSnapshot = "";

async function request(path, options = {}, kind = "json") {
  const response = await fetch(base + path, {
    ...options,
    headers: { Authorization: "Bearer " + token, ...options.headers },
    signal: AbortSignal.timeout(8000),
  });
  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.error || "Runner trả lỗi " + response.status);
  }
  return response[kind]();
}

function action(label, callback) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = "quiet";
  button.textContent = label;
  button.addEventListener("click", async () => {
    button.disabled = true;
    try { await callback(); }
    catch (error) { $("notice").textContent = error.message; }
    finally { button.disabled = false; }
  });
  return button;
}

function text(tag, content, className = "") {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = content;
  return node;
}

function detail(title, body) {
  if (activePreview) URL.revokeObjectURL(activePreview);
  activePreview = null;
  $("detail-title").textContent = title;
  $("detail-body").replaceChildren(body);
  if (!$("detail").open) $("detail").showModal();
}

async function preview(path, title) {
  const blob = await request(path, {}, "blob");
  const img = document.createElement("img");
  img.alt = title;
  detail(title, img);
  activePreview = URL.createObjectURL(blob);
  img.src = activePreview;
}

function fileData(file) {
  if (file.size > 5 * 1024 * 1024) throw new Error("Ảnh tối đa 5 MB.");
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result.split(",", 2)[1]);
    reader.onerror = () => reject(new Error("Không đọc được ảnh đã chọn."));
    reader.readAsDataURL(file);
  });
}

function renderQueue(jobs) {
  const snapshot = JSON.stringify(jobs);
  if (snapshot === queueSnapshot) return;
  queueSnapshot = snapshot;
  const list = $("jobs");
  list.replaceChildren();
  $("counts").textContent = jobs.length ? jobs.filter(j => j.status === "done").length + "/" + jobs.length + " bộ xong" : "";
  if (!jobs.length) list.append(text("p", "Chưa có bộ nào.", "hint"));
  for (const job of jobs) {
    const path = "/jobs/" + job.id + "/";
    const article = document.createElement("article");
    article.className = "job";
    const top = text("div", "", "row");
    const title = job.result?.split("/").at(-1) || job.input.name || job.input.occasion || "Bộ " + job.index;
    top.append(text("strong", title), text("span", labels[job.status] || job.status, "badge " + job.status));
    article.append(top, text("p", [
      "Style " + job.style, job.layout === "360" ? "360°" : "Hai mặt", job.qr ? "Có QR" : "Không QR",
    ].join(" · "), "hint"));
    if (job.note) article.append(text("p", job.note, "hint"));
    const actions = text("div", "", "actions");
    if (job.status === "done") {
      actions.append(
        action("Mockup", () => preview(path + "mockup-01.png", "Mockup")),
        action("File 26,5 × 15,5", () => preview(path + "in-265x155.png", "File in 26,5 × 15,5 cm")),
        action("File 22 × 4", () => preview(path + "in-220x40.png", "File in 22 × 4 cm")),
        action("Sao chép SEO", async () => {
          await navigator.clipboard.writeText(await request(path + "mo-ta-san-pham.txt", {}, "text"));
          $("notice").textContent = "Đã sao chép mô tả sản phẩm.";
        }),
        action("Mở thư mục", () => request(path + "open", { method: "POST" })),
      );
    } else {
      if (["failed", "interrupted"].includes(job.status)) {
        actions.append(action("Chạy lại", async () => {
          await request(path + "retry", { method: "POST" });
          await refresh();
        }));
      }
      actions.append(
        action("Sao chép lệnh", async () => {
          const { prompt } = await request(path + "prompt");
          await navigator.clipboard.writeText(prompt);
          $("notice").textContent = "Đã sao chép lệnh để dán vào Codex desktop.";
        }),
        action("Nhật ký", async () => {
          const { log } = await request(path + "log");
          detail("Nhật ký Codex", text("pre", log || "Chưa có nhật ký."));
        }),
      );
    }
    article.append(actions);
    list.append(article);
  }
}

async function refresh() {
  if (busy) return;
  busy = true;
  try {
    if (!token) throw new Error("Chưa nhập mã kết nối");
    const status = await request("/health");
    renderQueue(await request("/jobs"));
    $("connection-state").textContent = status.cli ? "Đã kết nối Codex CLI" : "Runner bật · chưa tìm thấy CLI";
    $("connection-state").classList.add("online");
    $("submit").disabled = submitting;
  } catch (error) {
    $("connection-state").textContent = token ? "Chưa kết nối được runner" : "Chưa nhập mã kết nối";
    $("connection-state").classList.remove("online");
    $("submit").disabled = true;
  } finally {
    busy = false;
  }
}

$("show-settings").addEventListener("click", () => {
  const open = $("connection").hidden;
  $("connection").hidden = !open;
  $("show-settings").setAttribute("aria-expanded", String(open));
  if (open) $("token").focus();
});

$("settings").addEventListener("submit", async event => {
  event.preventDefault();
  token = $("token").value.trim();
  await chrome.storage.local.set({ token });
  await refresh();
  $("notice").textContent = $("submit").disabled ? "Kiểm tra runner và mã kết nối." : "Đã lưu kết nối cục bộ.";
});

$("create").addEventListener("change", event => {
  if (event.target.name === "mode") $("details").hidden = event.target.value !== "custom";
  if (event.target.name === "count") {
    const qr = $("create").elements.qrCount;
    qr.max = event.target.value;
    if (+qr.value > +qr.max) qr.value = qr.max;
  }
});

$("create").addEventListener("submit", async event => {
  event.preventDefault();
  if (submitting) return;
  submitting = true;
  const form = event.currentTarget;
  const data = Object.fromEntries(new FormData(form));
  data.count = Number(data.count);
  data.qrCount = Number(data.qrCount);
  if (data.mode === "auto") {
    for (const key of ["artStyle", "name", "photo", "quote", "qrText"]) delete data[key];
  }
  const submit = $("submit");
  submit.disabled = true;
  try {
    const photo = $("photo-file").files[0];
    if (data.mode === "custom" && photo) {
      const uploaded = await request("/photo", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ data: await fileData(photo) }),
      });
      data.photo = uploaded.photo;
    }
    await request("/jobs", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data),
    });
    $("notice").textContent = "Đã thêm " + data.count + " bộ.";
  } catch (error) {
    $("notice").textContent = error.message;
  } finally {
    submitting = false;
    submit.disabled = !$("connection-state").classList.contains("online");
    await refresh();
  }
});

$("detail").addEventListener("close", () => {
  if (activePreview) URL.revokeObjectURL(activePreview);
  activePreview = null;
});
chrome.storage.local.get("token").then(saved => {
  token = saved.token || "";
  $("token").value = token;
  refresh();
  setInterval(refresh, 3500);
});
