
document.addEventListener("DOMContentLoaded", async () => {

    try {

        console.log("Loading candidate session...");

        const response = await fetch("/session-data");

        console.log("Session response status:", response.status);

        const data = await response.json();

        console.log("Session data:", data);


        if (!data.success) {

            console.error(
                "Session error:",
                data.message
            );

            window.location.href = "/login";

            return;
        }


        const candidate = data.candidate;

        console.log("Candidate:", candidate);


        // =====================================================
        // CANDIDATE NAME
        // =====================================================

        document.getElementById("candidateName").textContent =
            cleanValue(candidate.name, "Candidate");


        // =====================================================
        // APPLICATION ID
        // =====================================================

        document.getElementById("applicationId").textContent =
            cleanValue(
                candidate.application_id,
                "Not available"
            );


        // =====================================================
        // ROLE
        // =====================================================

        document.getElementById("candidateRole").textContent =
            cleanValue(
                candidate.role,
                "Not available"
            );


        // =====================================================
        // RESUME SCORE
        // =====================================================

        const score = cleanValue(
            candidate.score,
            "--"
        );

        document.getElementById("resumeScore").textContent =
            score === "--"
                ? "--"
                : `${score}/100`;


        // =====================================================
        // APPLICATION STATUS
        // =====================================================

        const status = cleanValue(
            candidate.status,
            "Pending"
        );

        document.getElementById("applicationStatus").textContent =
            status;


        updateStatus(status);


        // =====================================================
        // INTERVIEW DATE
        // =====================================================

        document.getElementById("interviewDate").textContent =
            cleanValue(
                candidate.interview_date,
                "Not scheduled"
            );


        // =====================================================
        // INTERVIEW TIME
        // =====================================================

        document.getElementById("interviewTime").textContent =
            cleanValue(
                candidate.interview_time,
                "Not scheduled"
            );

        // =====================================================
        // RESUME
        // =====================================================
        
        const resumeLink =
            document.getElementById("resumeLink");
        
        if (
            resumeLink &&
            candidate.resume_url &&
            cleanValue(candidate.resume_url, "") !== ""
        ) {
        
            const resumeUrl =
                cleanValue(candidate.resume_url, "");
        
            resumeLink.href = resumeUrl;
        
            resumeLink.target = "_blank";
        
            resumeLink.rel = "noopener noreferrer";
        
            resumeLink.style.display = "inline-flex";
        
        }
        else if (resumeLink) {
        
            resumeLink.textContent =
                "Resume unavailable";
        
            resumeLink.removeAttribute("href");
        
            resumeLink.style.opacity = "0.5";
        
            resumeLink.style.pointerEvents = "none";
        
        }
        // =====================================================
        // INTERVIEW BUTTON
        // =====================================================

        setupInterviewButton(candidate);


    }
    catch (error) {

        console.error(
            "Dashboard loading error:",
            error
        );

    }

});


/* =========================================================
   CLEAN N8N VALUES
========================================================= */

function cleanValue(value, fallback = "") {

    if (
        value === null ||
        value === undefined ||
        value === ""
    ) {
        return fallback;
    }

    return String(value)
        .replace(/^=/, "")
        .trim();

}


/* =========================================================
   STATUS
========================================================= */

function updateStatus(status) {

    const badge =
        document.getElementById("statusBadge");

    const progress =
        document.getElementById("statusProgress");


    const cleanStatus =
        cleanValue(status, "Pending");


    badge.textContent =
        cleanStatus;


    const normalized =
        cleanStatus.toLowerCase();


    if (
        normalized.includes("shortlist") ||
        normalized.includes("scheduled")
    ) {

        badge.classList.add("success");

        if (progress) {
            progress.style.width = "75%";
        }

    }
    else if (
        normalized.includes("reject")
    ) {

        badge.classList.add("danger");

        if (progress) {
            progress.style.width = "100%";
        }

    }
    else {

        badge.classList.add("pending");

        if (progress) {
            progress.style.width = "40%";
        }

    }

}


/* =========================================================
   INTERVIEW BUTTON
========================================================= */

function setupInterviewButton(candidate) {

    const button =
        document.getElementById(
            "startInterviewButton"
        );


    if (!button) {
        return;
    }


    const status =
        cleanValue(
            candidate.status,
            ""
        ).toLowerCase();


    const interview =
        cleanValue(
            candidate.interview,
            ""
        ).toLowerCase();


    const interviewDate =
        cleanValue(
            candidate.interview_date,
            ""
        );


    const interviewTime =
        cleanValue(
            candidate.interview_time,
            ""
        );


    /*
       Enable only when candidate is
       shortlisted and interview is scheduled.
    */

    if (
        status === "shortlisted" &&
        interview === "scheduled" &&
        interviewDate &&
        interviewTime
    ) {

        button.disabled = false;

        button.addEventListener(
            "click",
            () => {

                window.location.href =
                    "/interview";

            }
        );
        // button.addEventListener(
        //     "click",
        //     () => {
        //          window.location.href = "/interview-page";
        //     }
        // );
    }
    else {

        button.disabled = true;

    }

}