// ── Drag & Drop ──────────────────────────────────────────────
const dropZone = document.getElementById("dropZone");
const resumeInput = document.getElementById("resumeInput");
const fileList = document.getElementById("fileList");
let selectedFiles = [];

if (dropZone) {
  dropZone.addEventListener("click", (e) => {
    if (!e.target.closest("label")) resumeInput.click();
  });

  dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("drag-over");
  });

  dropZone.addEventListener("dragleave", () => dropZone.classList.remove("drag-over"));

  dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("drag-over");
    addFiles(Array.from(e.dataTransfer.files));
  });

  resumeInput.addEventListener("change", () => {
    addFiles(Array.from(resumeInput.files));
  });
}

function addFiles(newFiles) {
  const allowed = ["pdf", "docx", "txt"];
  newFiles.forEach((f) => {
    const ext = f.name.split(".").pop().toLowerCase();
    if (allowed.includes(ext) && !selectedFiles.find((x) => x.name === f.name)) {
      selectedFiles.push(f);
    }
  });
  syncInputFiles();
  renderFileList();
}

function removeFile(name) {
  selectedFiles = selectedFiles.filter((f) => f.name !== name);
  syncInputFiles();
  renderFileList();
}

function syncInputFiles() {
  const dt = new DataTransfer();
  selectedFiles.forEach((f) => dt.items.add(f));
  resumeInput.files = dt.files;
}

function renderFileList() {
  if (!fileList) return;
  fileList.innerHTML = "";
  const icons = { pdf: "📄", docx: "📝", txt: "📋" };
  selectedFiles.forEach((f) => {
    const ext = f.name.split(".").pop().toLowerCase();
    const size = (f.size / 1024).toFixed(1) + " KB";
    const div = document.createElement("div");
    div.className = "file-item";
    div.innerHTML = `
      <span class="file-name">${icons[ext] || "📎"} <span>${f.name}</span></span>
      <span style="color: var(--muted); font-size:0.78rem;">${size}</span>
      <button class="file-remove" title="Remove" onclick="removeFile('${f.name}')">✕</button>
    `;
    fileList.appendChild(div);
  });
}

// ── Character Counter ────────────────────────────────────────
const jobDesc = document.getElementById("jobDesc");
const charCount = document.getElementById("charCount");

if (jobDesc && charCount) {
  const update = () => {
    const c = jobDesc.value.length;
    charCount.textContent = `${c} character${c !== 1 ? "s" : ""}`;
  };
  jobDesc.addEventListener("input", update);
  update();
}

// ── Form Submit — Loading State ──────────────────────────────
const uploadForm = document.getElementById("uploadForm");
const submitBtn = document.getElementById("submitBtn");

if (uploadForm && submitBtn) {
  uploadForm.addEventListener("submit", (e) => {
    const jd = document.getElementById("jobDesc")?.value.trim();
    if (!jd) { e.preventDefault(); return; }
    if (selectedFiles.length === 0) { e.preventDefault(); return; }

    const btnText = submitBtn.querySelector(".btn-text");
    const btnLoader = submitBtn.querySelector(".btn-loader");
    if (btnText) btnText.classList.add("hidden");
    if (btnLoader) btnLoader.classList.remove("hidden");
    submitBtn.disabled = true;
  });
}

// ── Animate Score Rings on Results Page ─────────────────────
document.querySelectorAll(".ring-fill").forEach((ring) => {
  const target = ring.getAttribute("stroke-dasharray");
  ring.setAttribute("stroke-dasharray", "0 314.16");
  setTimeout(() => {
    ring.style.transition = "stroke-dasharray 1.2s cubic-bezier(0.25, 1, 0.5, 1)";
    ring.setAttribute("stroke-dasharray", target);
  }, 200);
});
