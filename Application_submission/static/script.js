// ============================================================
// N8N WEBHOOK
// ============================================================

const N8N_WEBHOOK_URL =
    "http://localhost:5678/webhook/student-application";


// ============================================================
// ELEMENTS
// ============================================================

const form =
    document.getElementById(
        "applicationForm"
    );

const submitButton =
    document.getElementById(
        "submitButton"
    );

const loading =
    document.getElementById(
        "loading"
    );

const result =
    document.getElementById(
        "result"
    );

const errorBox =
    document.getElementById(
        "error"
    );

const resultMessage =
    document.getElementById(
        "resultMessage"
    );

// const scoreElement =
//     document.getElementById(
//         "score"
//     );

// const applicationIdElement =
//     document.getElementById(
//         "applicationId"
//     );


// ============================================================
// FORM SUBMIT
// ============================================================

form.addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        // ----------------------------------------------------
        // RESET UI
        // ----------------------------------------------------

        result.classList.add(
            "hidden"
        );

        errorBox.classList.add(
            "hidden"
        );

        loading.classList.remove(
            "hidden"
        );

        submitButton.disabled = true;

        submitButton.textContent =
            "Submitting...";


        try {

            // ------------------------------------------------
            // GET FORM DATA
            // ------------------------------------------------

            const formData =
                new FormData(form);


            // ------------------------------------------------
            // GET RESUME
            // ------------------------------------------------

            const resume =
                document.getElementById(
                    "Resume"
                ).files[0];


            if (!resume) {

                throw new Error(
                    "Please select your resume."
                );

            }


            // ------------------------------------------------
            // PDF VALIDATION
            // ------------------------------------------------

            const fileName =
                resume.name.toLowerCase();

            const isPDF =
                resume.type ===
                    "application/pdf"
                ||
                fileName.endsWith(".pdf");


            if (!isPDF) {

                throw new Error(
                    "Only PDF resume files are allowed."
                );

            }


            // ------------------------------------------------
            // SIZE VALIDATION
            // ------------------------------------------------

            const maxSize =
                10 * 1024 * 1024;


            if (
                resume.size >
                maxSize
            ) {

                throw new Error(
                    "Resume must be smaller than 10 MB."
                );

            }


            // ------------------------------------------------
            // DEBUG
            // ------------------------------------------------

            console.log(
                "Submitting application..."
            );

            console.log(
                "Endpoint:",
                N8N_WEBHOOK_URL
            );

            console.log(
                "Name:",
                formData.get("Name")
            );

            console.log(
                "Email:",
                formData.get("Email")
            );

            console.log(
                "Phone:",
                formData.get("Phone")
            );

            console.log(
                "Role:",
                formData.get("Role")
            );

            console.log(
                "Education:",
                formData.get("Education")
            );

            console.log(
                "Resume:",
                resume.name
            );


            // ------------------------------------------------
            // SEND TO N8N
            // ------------------------------------------------

            const response =
                await fetch(
                    N8N_WEBHOOK_URL,
                    {
                        method: "POST",

                        body: formData
                    }
                );


            // ------------------------------------------------
            // READ RESPONSE
            // ------------------------------------------------

            const responseText =
                await response.text();


            console.log(
                "n8n response:",
                responseText
            );


            let data;


            try {

                data =
                    JSON.parse(
                        responseText
                    );

            } catch (jsonError) {

                throw new Error(
                    "n8n returned an invalid response."
                );

            }


            // ------------------------------------------------
            // CHECK HTTP STATUS
            // ------------------------------------------------

            if (!response.ok) {

                throw new Error(
                    data.error
                    ||
                    data.message
                    ||
                    "Unable to submit application."
                );

            }


            // ------------------------------------------------
            // CHECK SUCCESS
            // ------------------------------------------------

            if (!data.success) {

                throw new Error(
                    data.error
                    ||
                    data.message 
                    ||
                    "Application submission failed."
                );

            }


            // ------------------------------------------------
            // GET SCORE
            // ------------------------------------------------

            // const score =
            //     Number(
            //         data.Score
            //     );


            // ------------------------------------------------
            // SHOW RESULT
            // ------------------------------------------------

            // scoreElement.textContent =
            //     Number.isFinite(score)
            //         ? score
            //         : "0";


            // applicationIdElement.textContent =
            //     data.application_id
            //     ||
            //     "Not available";


            // resultMessage.textContent =
            //     score > 70
            //         ? "Your application has been shortlisted."
            //         : "Your application has been received and evaluated.";


            // result.classList.remove(
            //     "hidden"
            // );
            resultMessage.textContent =
                "Your application has been submitted successfully. We will notify you later.";
            
            result.classList.remove("hidden");


            // ------------------------------------------------
            // RESET FORM
            // ------------------------------------------------

            form.reset();


            console.log(
                "Application submitted successfully."
            );


        } catch (error) {

            console.error(
                "Application submission error:",
                error
            );


            errorBox.textContent =
                error.message
                ||
                "Unable to submit your application.";


            errorBox.classList.remove(
                "hidden"
            );

        } finally {

            // ------------------------------------------------
            // RESET BUTTON
            // ------------------------------------------------

            loading.classList.add(
                "hidden"
            );

            submitButton.disabled =
                false;

            submitButton.textContent =
                "Submit Application";

        }

    }
);

// ============================================================
// N8N WEBHOOK
// ============================================================
const resumeInput = document.getElementById("Resume");
const resumeTitle = document.getElementById("resume-title");
const resumeName = document.getElementById("resume-name");

resumeInput.addEventListener("change", function () {

    if (this.files && this.files.length > 0) {

        const file = this.files[0];

        resumeTitle.textContent = "Resume selected";
        resumeName.textContent = file.name;

    } else {

        resumeTitle.textContent = "Upload your resume";
        resumeName.textContent = "PDF document only";

    }

});