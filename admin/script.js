
const API_URL = "http://localhost:5678/webhook/admin-applicants";

let applicants = [];
let filteredApplicants = [];

// -------------------------
// DOM ELEMENTS
// -------------------------

const totalApplicantsEl = document.getElementById("total-applicants");
const completedInterviewsEl = document.getElementById("completed-interviews");
const pendingInterviewsEl = document.getElementById("pending-interviews");
const averageScoreEl = document.getElementById("average-score");

const applicantsTableBody = document.getElementById("applicants-table-body");
const recentApplicantsBody = document.getElementById("recent-applicants-body");
const interviewsTableBody = document.getElementById("interviews-table-body");

const searchInput = document.getElementById("applicant-search");
const statusFilter = document.getElementById("status-filter");

const refreshBtn = document.getElementById("refresh-btn");
const exportBtn = document.getElementById("export-excel-btn");

const loadingState = document.getElementById("applicants-loading");
const emptyState = document.getElementById("applicants-empty-state");
const errorState = document.getElementById("applicants-error-state");

const dashboardEmptyState = document.getElementById("dashboard-empty-state");
const interviewsEmptyState = document.getElementById("interviews-empty-state");

const modal = document.getElementById("applicant-modal");
const modalContent = document.getElementById("applicant-details-content");
const closeModalBtn = document.getElementById("close-modal-btn");

// -------------------------
// HELPER FUNCTIONS
// -------------------------

function escapeHTML(value) {
    return String(value ?? "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

function getInterviewStatus(applicant) {
    return String(applicant["Interview"] || "Pending").trim();
}

function getApplicationStatus(applicant) {
    return String(applicant["Status"] || "Unknown").trim();
}

function isCompleted(applicant) {
    const status = getInterviewStatus(applicant).toLowerCase();

    return [
        "completed",
        "complete",
        "finished",
        "done"
    ].includes(status);
}

function getScore(applicant) {
    const value = applicant["Score"];

    if (value === null || value === undefined || value === "") {
        return null;
    }

    const score = Number(value);

    return Number.isFinite(score) ? score : null;
}

function formatDate(value) {
    if (!value) return "—";

    const raw = String(value).trim();

    // Handle YYYY-MM-DD without timezone shifting.
    if (/^\d{4}-\d{2}-\d{2}$/.test(raw)) {
        const [year, month, day] = raw.split("-");

        const date = new Date(Number(year), Number(month) - 1, Number(day));

        return date.toLocaleDateString("en-IN", {
            day: "2-digit",
            month: "short",
            year: "numeric"
        });
    }

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return escapeHTML(value);
    }

    return date.toLocaleDateString("en-IN", {
        day: "2-digit",
        month: "short",
        year: "numeric"
    });
}

function formatDateTime(value) {
    if (!value) return "—";

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return escapeHTML(value);
    }

    return date.toLocaleString("en-IN", {
        dateStyle: "medium",
        timeStyle: "short"
    });
}

function getStatusClass(status) {
    const value = String(status || "").trim().toLowerCase();

    if (
        value.includes("complete") ||
        value === "done" ||
        value === "finished"
    ) {
        return "status-completed";
    }

    if (
        value.includes("progress") ||
        value.includes("ongoing") ||
        value.includes("started")
    ) {
        return "status-in-progress";
    }

    if (
        value.includes("fail") ||
        value.includes("reject") ||
        value.includes("decline")
    ) {
        return "status-failed";
    }

    return "status-pending";
}

function getApplicantName(applicant) {
    return applicant["Name"] || "Unnamed Applicant";
}

function getApplicationId(applicant) {
    return String(applicant["Application ID"] || "");
}

function getScoreClass(score) {
    if (score === null) return "";

    if (score >= 80) return "score-high";
    if (score >= 60) return "score-medium";

    return "score-low";
}

function formatScore(score) {
    return score !== null ? score : "—";
}

function getResumeUrl(applicant) {
    return String(applicant["Resume Url"] || "").trim();
}

function isValidHttpUrl(value) {
    try {
        const url = new URL(value);
        return url.protocol === "http:" || url.protocol === "https:";
    } catch {
        return false;
    }
}

// -------------------------
// FETCH DATA FROM N8N
// -------------------------

async function fetchApplicants() {
    if (loadingState) {
        loadingState.classList.remove("hidden");
    }

    if (errorState) {
        errorState.classList.add("hidden");
    }

    if (emptyState) {
        emptyState.classList.add("hidden");
    }

    if (refreshBtn) {
        refreshBtn.disabled = true;
        refreshBtn.textContent = "Loading...";
    }

    try {
        const response = await fetch(API_URL, {
            method: "GET"
        });

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        const data = await response.json();

        if (!data.success || !Array.isArray(data.applicants)) {
            throw new Error("Invalid response received from n8n.");
        }

        applicants = data.applicants;
        filteredApplicants = [...applicants];

        updateDashboard();
        renderApplicants();
        renderRecentApplicants();
        renderInterviews();
        applyFilters();

        if (dashboardEmptyState) {
            dashboardEmptyState.classList.toggle(
                "hidden",
                applicants.length > 0
            );
        }

    } catch (error) {
        console.error("Failed to fetch applicants:", error);

        if (errorState) {
            errorState.classList.remove("hidden");
        }

    } finally {
        if (loadingState) {
            loadingState.classList.add("hidden");
        }

        if (refreshBtn) {
            refreshBtn.disabled = false;
            refreshBtn.innerHTML = "↻ Refresh";
        }
    }
}

// -------------------------
// DASHBOARD STATISTICS
// -------------------------

function updateDashboard() {
    const total = applicants.length;

    const completed = applicants.filter(isCompleted).length;

    const pending = total - completed;

    const scores = applicants
        .map(getScore)
        .filter(score => score !== null);

    const average = scores.length
        ? scores.reduce((sum, score) => sum + score, 0) / scores.length
        : 0;

    if (totalApplicantsEl) {
        totalApplicantsEl.textContent = total;
    }

    if (completedInterviewsEl) {
        completedInterviewsEl.textContent = completed;
    }

    if (pendingInterviewsEl) {
        pendingInterviewsEl.textContent = pending;
    }

    if (averageScoreEl) {
        averageScoreEl.textContent = scores.length
            ? `${average.toFixed(1)}%`
            : "0%";
    }
}

// -------------------------
// APPLICANTS TABLE
// HTML columns:
// Applicant | Application ID | Email | Phone
// | Status | Score | Date | Action
// -------------------------

function renderApplicants() {
    if (!applicantsTableBody) return;

    if (filteredApplicants.length === 0) {
        applicantsTableBody.innerHTML = "";
        return;
    }

    applicantsTableBody.innerHTML = filteredApplicants.map(applicant => {
        const name = getApplicantName(applicant);
        const applicationId = getApplicationId(applicant);
        const score = getScore(applicant);
        const status = getApplicationStatus(applicant);

        return `
            <tr>
                <td>
                    <strong class="applicant-name">${escapeHTML(name)}</strong>
                </td>

                <td>${escapeHTML(applicationId || "—")}</td>

                <td>${escapeHTML(applicant["Email"] || "—")}</td>

                <td>${escapeHTML(applicant["Phone"] || "—")}</td>

                <td>
                    <span class="status-badge ${getStatusClass(status)}">
                        ${escapeHTML(status)}
                    </span>
                </td>

                <td>
                    <span class="score ${getScoreClass(score)}">
                        ${escapeHTML(formatScore(score))}
                    </span>
                </td>

                <td>${formatDate(applicant["Created At"])}</td>

                <td>
                    <button
                        class="action-btn view-applicant-btn"
                        type="button"
                        data-application-id="${escapeHTML(applicationId)}"
                    >
                        View
                    </button>
                </td>
            </tr>
        `;
    }).join("");
}

// -------------------------
// RECENT APPLICANTS
// HTML columns: 9
// -------------------------

function renderRecentApplicants() {
    if (!recentApplicantsBody) return;

    const recent = [...applicants]
        .sort((a, b) => {
            return new Date(b["Created At"] || 0) -
                   new Date(a["Created At"] || 0);
        })
        .slice(0, 5);

    if (!recent.length) {
        recentApplicantsBody.innerHTML = "";

        if (dashboardEmptyState) {
            dashboardEmptyState.classList.remove("hidden");
        }

        return;
    }

    if (dashboardEmptyState) {
        dashboardEmptyState.classList.add("hidden");
    }

    recentApplicantsBody.innerHTML = recent.map(applicant => {
        const name = getApplicantName(applicant);
        const applicationId = getApplicationId(applicant);
        const interviewStatus = getInterviewStatus(applicant);
        const status = getApplicationStatus(applicant);
        const score = getScore(applicant);

        return `
            <tr>
                <td>
                    <strong class="applicant-name">${escapeHTML(name)}</strong>
                </td>

                <td>${escapeHTML(applicationId || "—")}</td>

                <td>${escapeHTML(applicant["Email"] || "—")}</td>

                <td>${escapeHTML(applicant["Phone"] || "—")}</td>

                <td>
                    <span class="status-badge ${getStatusClass(status)}">
                        ${escapeHTML(status)}
                    </span>
                </td>

                <td>
                    <span class="status-badge ${getStatusClass(interviewStatus)}">
                        ${escapeHTML(interviewStatus)}
                    </span>
                </td>

                <td>
                    <span class="score ${getScoreClass(score)}">
                        ${escapeHTML(formatScore(score))}
                    </span>
                </td>

                <td>${formatDate(applicant["Created At"])}</td>

                <td>
                    <button
                        class="action-btn view-applicant-btn"
                        type="button"
                        data-application-id="${escapeHTML(applicationId)}"
                    >
                        View
                    </button>
                </td>
            </tr>
        `;
    }).join("");
}

// -------------------------
// INTERVIEW QUESTION COUNT
// -------------------------

function getQuestionCount(history) {
    if (!history) return 0;

    if (Array.isArray(history)) {
        return history.length;
    }

    if (typeof history === "object") {
        return Object.keys(history).length;
    }

    const text = String(history).trim();

    if (!text) return 0;

    try {
        const parsed = JSON.parse(text);

        if (Array.isArray(parsed)) {
            return parsed.length;
        }

        if (parsed && typeof parsed === "object") {
            // Count actual question entries if structured.
            if (Array.isArray(parsed.questions)) {
                return parsed.questions.length;
            }

            if (Array.isArray(parsed.answers)) {
                return parsed.answers.length;
            }

            return Object.keys(parsed).length;
        }
    } catch {
        // If it's plain text, count question-like markers.
        const matches = text.match(/(?:question\s*\d+|Q\s*\d+)\s*[:.)-]/gi);
        return matches ? matches.length : 1;
    }

    return 0;
}

// -------------------------
// INTERVIEWS TABLE
// HTML columns:
// Applicant | Application ID | Status | Questions
// | Score | Started At | Completed At
// -------------------------

function renderInterviews() {
    if (!interviewsTableBody) return;

    const interviewApplicants = applicants.filter(applicant => {
        const status = getInterviewStatus(applicant).toLowerCase();

        const history = applicant["Coversation_History"];
        const report = applicant["Interview Report"];

        return (
            status !== "not applicable" ||
            Boolean(history) ||
            Boolean(report)
        );
    });

    if (interviewApplicants.length === 0) {
        interviewsTableBody.innerHTML = "";

        if (interviewsEmptyState) {
            interviewsEmptyState.classList.remove("hidden");
        }

        return;
    }

    if (interviewsEmptyState) {
        interviewsEmptyState.classList.add("hidden");
    }

    interviewsTableBody.innerHTML = interviewApplicants.map(applicant => {
        const score = getScore(applicant);
        const interviewStatus = getInterviewStatus(applicant);
        const history = applicant["Coversation_History"] || "";
        const questionCount = getQuestionCount(history);

        // Use actual interview timestamps when available.
        const startedAt =
            applicant["Started At"] ||
            applicant["Interview Started At"] ||
            applicant["Interview Start Time"] ||
            "";

        const completedAt =
            applicant["Completed At"] ||
            applicant["Interview Completed At"] ||
            applicant["Interview End Time"] ||
            "";

        return `
            <tr>
                <td>${escapeHTML(getApplicantName(applicant))}</td>

                <td>${escapeHTML(getApplicationId(applicant) || "—")}</td>

                <td>
                    <span class="status-badge ${getStatusClass(interviewStatus)}">
                        ${escapeHTML(interviewStatus)}
                    </span>
                </td>

                <td>${questionCount}</td>

                <td>
                    <span class="score ${getScoreClass(score)}">
                        ${escapeHTML(formatScore(score))}
                    </span>
                </td>

                <td>${formatDateTime(startedAt)}</td>

                <td>${formatDateTime(completedAt)}</td>
            </tr>
        `;
    }).join("");
}

// -------------------------
// SEARCH AND FILTER
// -------------------------

function applyFilters() {
    const search = searchInput
        ? searchInput.value.trim().toLowerCase()
        : "";

    const selectedStatus = statusFilter
        ? statusFilter.value.toLowerCase()
        : "all";

    filteredApplicants = applicants.filter(applicant => {
        const searchableText = [
            applicant["Name"],
            applicant["Email"],
            applicant["Application ID"],
            applicant["Phone"],
            applicant["Role"],
            applicant["Education"],
            applicant["Status"],
            applicant["Interview"]
        ]
            .join(" ")
            .toLowerCase();

        const matchesSearch = searchableText.includes(search);

        const interviewStatus = getInterviewStatus(applicant).toLowerCase();

        let matchesStatus = true;

        if (selectedStatus === "completed") {
            matchesStatus = isCompleted(applicant);
        } else if (selectedStatus === "pending") {
            matchesStatus = !isCompleted(applicant);
        } else if (selectedStatus === "in-progress") {
            matchesStatus =
                interviewStatus.includes("progress") ||
                interviewStatus.includes("ongoing") ||
                interviewStatus.includes("started");
        }

        return matchesSearch && matchesStatus;
    });

    renderApplicants();

    if (emptyState) {
        emptyState.classList.toggle(
            "hidden",
            filteredApplicants.length > 0
        );
    }
}

// -------------------------
// APPLICANT DETAILS MODAL
// -------------------------

function viewApplicant(applicationId) {
    const applicant = applicants.find(
        item => getApplicationId(item) === String(applicationId)
    );

    if (!applicant || !modal || !modalContent) return;

    const history = applicant["Coversation_History"] || "";
    const report = applicant["Interview Report"] || "";
    const recommendation = applicant["Recommendation"] || "";
    const resumeUrl = getResumeUrl(applicant);

    // Conversation display.
    const conversationValue =
        typeof history === "string"
            ? history.trim()
            : JSON.stringify(history, null, 2);

    let conversationHTML;

    if (!conversationValue) {
        conversationHTML = `
            <p>No conversation recorded.</p>
        `;
    } else if (isValidHttpUrl(conversationValue)) {
        conversationHTML = `
            <a
                href="${escapeHTML(conversationValue)}"
                target="_blank"
                rel="noopener noreferrer"
                class="resume-link"
            >
                View Conversation ↗
            </a>
        `;
    } else {
        conversationHTML = `
            <pre class="answer-card">${escapeHTML(conversationValue)}</pre>
        `;
    }

    // Resume display.
    const resumeHTML = isValidHttpUrl(resumeUrl)
        ? `
            <a
                href="${escapeHTML(resumeUrl)}"
                target="_blank"
                rel="noopener noreferrer"
                class="resume-link"
            >
                View Resume ↗
            </a>
        `
        : "No valid resume link available";

    const score = getScore(applicant);
    // Interview Report link.
    const reportUrl = String(report).trim();
    
    const reportHTML = isValidHttpUrl(reportUrl)
        ? `
            <a
                href="${escapeHTML(reportUrl)}"
                target="_blank"
                rel="noopener noreferrer"
                class="resume-link"
            >
                View Interview Report ↗
            </a>
        `
        : "No interview report link available";
    modalContent.innerHTML = `
        <div class="details-grid">

            <div class="detail-item">
                <label>Applicant Name</label>
                <p>${escapeHTML(applicant["Name"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Application ID</label>
                <p>${escapeHTML(applicant["Application ID"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Email</label>
                <p>${escapeHTML(applicant["Email"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Phone</label>
                <p>${escapeHTML(applicant["Phone"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Role</label>
                <p>${escapeHTML(applicant["Role"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Education</label>
                <p>${escapeHTML(applicant["Education"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Application Status</label>
                <p>
                    <span class="status-badge ${getStatusClass(applicant["Status"])}">
                        ${escapeHTML(applicant["Status"] || "Unknown")}
                    </span>
                </p>
            </div>

            <div class="detail-item">
                <label>Interview Status</label>
                <p>
                    <span class="status-badge ${getStatusClass(applicant["Interview"])}">
                        ${escapeHTML(getInterviewStatus(applicant))}
                    </span>
                </p>
            </div>

            <div class="detail-item">
                <label>Score</label>
                <p>${score !== null ? escapeHTML(score) : "Not scored"}</p>
            </div>

            <div class="detail-item">
                <label>Interview Date</label>
                <p>${formatDate(applicant["Interview Date"])}</p>
            </div>

            <div class="detail-item">
                <label>Interview Time</label>
                <p>${escapeHTML(applicant["Interview Time"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Timezone</label>
                <p>${escapeHTML(applicant["Timezone"] || "—")}</p>
            </div>

            <div class="detail-item">
                <label>Applied At</label>
                <p>${formatDateTime(applicant["Created At"])}</p>
            </div>

            <div class="detail-item">
                <label>Last Updated</label>
                <p>${formatDateTime(applicant["Last Updated"])}</p>
            </div>

        </div>

        <div class="answer-section">
            <h3>Resume</h3>
            <div class="answer-card">
                ${resumeHTML}
            </div>
        </div>

        <div class="answer-section">
            <h3>Conversation History</h3>
            <div class="answer-card">
                ${conversationHTML}
            </div>
        </div>

        <div class="answer-section">
            <h3>Interview Report</h3>
            <div class="answer-card">
                ${reportHTML}
            </div>
        </div>

        <div class="answer-section">
            <h3>Recommendation</h3>
            <pre class="answer-card">${escapeHTML(recommendation || "No recommendation available.")}</pre>
        </div>
    `;

    modal.classList.remove("hidden");
}

function closeModal() {
    if (modal) {
        modal.classList.add("hidden");
    }
}

// -------------------------
// EXPORT DATA (CSV / EXCEL COMPATIBLE)
// -------------------------

function exportExcel() {
    if (!applicants.length) {
        alert("No applicant data available to export.");
        return;
    }

    const headers = [
        "Application ID",
        "Name",
        "Email",
        "Phone",
        "Role",
        "Education",
        "Status",
        "Interview",
        "Score",
        "Interview Date",
        "Interview Time",
        "Timezone",
        "Resume Url",
        "Created At",
        "Last Updated",
        "Coversation_History",
        "Interview Report",
        "Recommendation"
    ];

    const csvEscape = value => {
        let text = String(value ?? "");

        // Prevent Excel formula injection.
        if (/^[=+\-@]/.test(text)) {
            text = "'" + text;
        }

        return `"${text.replace(/"/g, '""')}"`;
    };

    const rows = applicants.map(applicant =>
        headers.map(header => csvEscape(applicant[header]))
    );

    const csv = [
        headers.map(csvEscape).join(","),
        ...rows.map(row => row.join(","))
    ].join("\r\n");

    // BOM helps Excel correctly display Unicode text.
    const blob = new Blob(
        ["\uFEFF" + csv],
        { type: "text/csv;charset=utf-8;" }
    );

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = `Applicants_${new Date().toISOString().slice(0, 10)}.csv`;

    document.body.appendChild(link);
    link.click();
    link.remove();

    setTimeout(() => URL.revokeObjectURL(url), 1000);
}

// -------------------------
// NAVIGATION
// -------------------------

function showSection(sectionName) {
    document.querySelectorAll(".page-section").forEach(section => {
        section.classList.remove("active");
    });

    document.querySelectorAll(".nav-link").forEach(link => {
        link.classList.remove("active");
    });

    const section = document.getElementById(`${sectionName}-section`);

    if (section) {
        section.classList.add("active");
    }

    const navLink = document.querySelector(
        `.nav-link[data-section="${sectionName}"]`
    );

    if (navLink) {
        navLink.classList.add("active");
    }

    const title = document.getElementById("page-title");

    if (title) {
        const titles = {
            dashboard: "Dashboard",
            applicants: "Applicants",
            interviews: "Interviews"
        };

        title.textContent = titles[sectionName] || "Dashboard";
    }
}

// -------------------------
// EVENT LISTENERS
// -------------------------

if (searchInput) {
    searchInput.addEventListener("input", applyFilters);
}

if (statusFilter) {
    statusFilter.addEventListener("change", applyFilters);
}

if (refreshBtn) {
    refreshBtn.addEventListener("click", fetchApplicants);
}

if (exportBtn) {
    exportBtn.addEventListener("click", exportExcel);
}

if (closeModalBtn) {
    closeModalBtn.addEventListener("click", closeModal);
}

// Click outside modal to close.
if (modal) {
    modal.addEventListener("click", event => {
        if (event.target === modal) {
            closeModal();
        }
    });
}

// Close modal with Escape key.
document.addEventListener("keydown", event => {
    if (event.key === "Escape" && modal && !modal.classList.contains("hidden")) {
        closeModal();
    }
});

// Navigation.
document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", event => {
        event.preventDefault();

        const sectionName = link.dataset.section;

        if (sectionName) {
            showSection(sectionName);
        }
    });
});

// View buttons - event delegation.
document.addEventListener("click", event => {
    const viewButton = event.target.closest(".view-applicant-btn");

    if (viewButton) {
        viewApplicant(viewButton.dataset.applicationId);
    }
});

// View All applicants.
document.querySelectorAll("[data-section-link]").forEach(button => {
    button.addEventListener("click", () => {
        showSection(button.dataset.sectionLink);
    });
});

// -------------------------
// START
// -------------------------

fetchApplicants();
