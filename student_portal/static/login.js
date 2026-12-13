const loginForm =
    document.getElementById("loginForm");

const loginButton =
    document.getElementById("loginButton");

const loading =
    document.getElementById("loading");

const error =
    document.getElementById("error");


/* =========================================================
   LOGIN
========================================================= */

loginForm.addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();


        /* -----------------------------------------------------
           GET VALUES
        ----------------------------------------------------- */

        const applicationId =
            document
                .getElementById("application_id")
                .value
                .trim();


        const email =
            document
                .getElementById("email")
                .value
                .trim()
                .toLowerCase();


        /* -----------------------------------------------------
           CLEAR ERROR
        ----------------------------------------------------- */

        error.textContent = "";

        error.classList.add(
            "hidden"
        );


        /* -----------------------------------------------------
           BASIC VALIDATION
        ----------------------------------------------------- */

        if (!applicationId) {

            showError(
                "Please enter your Application ID."
            );

            return;

        }


        if (!email) {

            showError(
                "Please enter your registered email."
            );

            return;

        }


        /* -----------------------------------------------------
           LOADING
        ----------------------------------------------------- */

        loginButton.disabled = true;

        loading.classList.remove(
            "hidden"
        );


        try {


            /* -------------------------------------------------
               SEND TO FLASK
            ------------------------------------------------- */

            const response =
                await fetch(
                    "/student-login",
                    {

                        method: "POST",

                        headers: {

                            "Content-Type":
                                "application/json"

                        },

                        body:
                            JSON.stringify({

                                application_id:
                                    applicationId,

                                email:
                                    email

                            })

                    }
                );


            /* -------------------------------------------------
               READ RESPONSE
            ------------------------------------------------- */

            const data =
                await response.json();


            console.log(
                "Login response:",
                data
            );


            /* -------------------------------------------------
               SUCCESS
            ------------------------------------------------- */

            if (
                data.success === true
            ) {

                window.location.href =
                    data.redirect ||
                    "/dashboard";

                return;

            }


            /* -------------------------------------------------
               FAILED
            ------------------------------------------------- */

            showError(

                data.message ||
                "Invalid Application ID or Email."

            );


        }

        catch (errorObject) {

            console.error(
                "Login error:",
                errorObject
            );


            showError(
                "Unable to connect to the recruitment system."
            );

        }


        finally {

            loginButton.disabled =
                false;

            loading.classList.add(
                "hidden"
            );

        }

    }
);


/* =========================================================
   SHOW ERROR
========================================================= */

function showError(message) {

    error.textContent =
        message;

    error.classList.remove(
        "hidden"
    );

}