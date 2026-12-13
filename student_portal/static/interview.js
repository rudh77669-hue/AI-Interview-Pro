// document.addEventListener("DOMContentLoaded", async () => {

//     console.log("Interview page loaded.");

//     try {

//         const response =
//             await fetch("/session-data");

//         const data =
//             await response.json();

//         console.log("Session:", data);

//         if (!data.success) {

//             window.location.href = "/login";

//             return;
//         }

//         const candidate =
//             data.candidate;

//         console.log(
//             "Interview candidate:",
//             candidate
//         );

//         document.getElementById("question").textContent =
//             `Welcome ${cleanValue(candidate.name, "Candidate")}. Your interview is ready to begin.`;

//         document.getElementById("aiStatus").textContent =
//             "AI Interviewer Ready";

//     }
//     catch (error) {

//         console.error(
//             "Interview page error:",
//             error
//         );

//     }

// });


// function cleanValue(
//     value,
//     fallback = ""
// ) {

//     if (
//         value === null ||
//         value === undefined ||
//         value === ""
//     ) {

//         return fallback;

//     }

//     return String(value)
//         .replace(/^=/, "")
//         .trim();

// }


// document
//     .getElementById("endInterviewButton")
//     .addEventListener("click", () => {

//         window.location.href =
//             "/dashboard";

//     });


//this is myyy


// document.addEventListener("DOMContentLoaded", async () => {

//     console.log("Interview page loaded.");

//     // =====================================================
//     // ELEMENTS
//     // =====================================================

//     const questionElement =
//         document.getElementById("question");

//     const questionNumberElement =
//         document.getElementById("questionNumber");

//     const aiStatusElement =
//         document.getElementById("aiStatus");

//     const micStatusElement =
//         document.getElementById("micStatus");

//     const endButton =
//         document.getElementById("endInterviewButton");


//     // =====================================================
//     // LOAD CANDIDATE SESSION
//     // =====================================================

//     try {

//         const sessionResponse =
//             await fetch("/session-data");


//         const sessionData =
//             await sessionResponse.json();


//         console.log(
//             "Session:",
//             sessionData
//         );


//         if (!sessionData.success) {

//             window.location.href =
//                 "/login";

//             return;
//         }


//         const candidate =
//             sessionData.candidate;


//         console.log(
//             "Interview candidate:",
//             candidate
//         );


//         // =================================================
//         // SHOW CANDIDATE NAME
//         // =================================================

//         aiStatusElement.textContent =
//             "Preparing your interview...";


//         questionElement.textContent =
//             `Welcome ${cleanValue(
//                 candidate.name,
//                 "Candidate"
//             )}. Preparing your first question...`;


//         // =================================================
//         // START FRONTEND INTERVIEW
//         // =================================================

//         await startInterview();


//     }
//     catch (error) {

//         console.error(
//             "Interview page error:",
//             error
//         );


//         questionElement.textContent =
//             "Unable to start the interview.";

//         aiStatusElement.textContent =
//             "Interview Error";

//     }


//     // =====================================================
//     // END INTERVIEW
//     // =====================================================

//     if (endButton) {

//         endButton.addEventListener(
//             "click",
//             () => {

//                 window.location.href =
//                     "/dashboard";

//             }
//         );

//     }

// });


// // =========================================================
// // START INTERVIEW
// // =========================================================

// async function startInterview() {

//     console.log(
//         "Requesting first interview question..."
//     );


//     const questionElement =
//         document.getElementById("question");

//     const questionNumberElement =
//         document.getElementById("questionNumber");

//     const aiStatusElement =
//         document.getElementById("aiStatus");

//     const micStatusElement =
//         document.getElementById("micStatus");


//     try {

//         // =================================================
//         // CALL FLASK
//         // =================================================

//         const response =
//             await fetch(
//                 "/api/interview/start",
//                 {
//                     method: "POST",

//                     headers: {
//                         "Content-Type":
//                             "application/json"
//                     }
//                 }
//             );


//         console.log(
//             "Interview start status:",
//             response.status
//         );


//         const data =
//             await response.json();


//         console.log(
//             "Interview start response:",
//             data
//         );


//         // =================================================
//         // CHECK RESPONSE
//         // =================================================

//         if (!response.ok || !data.success) {

//             throw new Error(
//                 data.message ||
//                 "Unable to start interview."
//             );

//         }


//         // =================================================
//         // DISPLAY QUESTION
//         // =================================================

//         questionNumberElement.textContent =
//             data.question_number;


//         questionElement.textContent =
//             data.question;


//         aiStatusElement.textContent =
//             "AI Interviewer";


//         micStatusElement.textContent =
//             "🎤 Waiting for your response...";


//         console.log(
//             "Question displayed:",
//             data.question
//         );
//         // START MICROPHONE
//         // =================================================
        
//         setTimeout(() => {
        
//             startListening();
        
//         }, 1000);

//     }
//     catch (error) {

//         console.error(
//             "Start interview error:",
//             error
//         );


//         questionElement.textContent =
//             "Unable to load interview question.";


//         aiStatusElement.textContent =
//             "Interview Error";


//         micStatusElement.textContent =
//             "Please try again.";

//     }

// }


// // =========================================================
// // CLEAN VALUE
// // =========================================================

// function cleanValue(
//     value,
//     fallback = ""
// ) {

//     if (
//         value === null ||
//         value === undefined ||
//         value === ""
//     ) {

//         return fallback;

//     }


//     return String(value)
//         .replace(/^=/, "")
//         .trim();

// }

// // =========================================================
// // BROWSER SPEECH RECOGNITION
// // =========================================================

// let recognition = null;
// let isListening = false;


// function startListening() {

//     const SpeechRecognition =
//         window.SpeechRecognition ||
//         window.webkitSpeechRecognition;


//     if (!SpeechRecognition) {

//         alert(
//             "Speech recognition is not supported in this browser. Please use Google Chrome."
//         );

//         return;
//     }


//     recognition =
//         new SpeechRecognition();


//     recognition.lang = "en-US";

//     recognition.continuous = false;

//     recognition.interimResults = false;


//     recognition.onstart = () => {

//         isListening = true;

//         console.log(
//             "🎤 Candidate is speaking..."
//         );


//         document.getElementById(
//             "micStatus"
//         ).textContent =
//             "🎤 Listening...";
//     };


//     recognition.onresult = (event) => {

//         const answer =
//             event.results[0][0].transcript;


//         console.log(
//             "Candidate answer:",
//             answer
//         );


//         document.getElementById(
//             "micStatus"
//         ).textContent =
//             "Answer received";


//         // TEMPORARY
//         // We will send this answer to Flask
//         // in the next step.

//     };


//     recognition.onerror = (event) => {

//         console.error(
//             "Speech recognition error:",
//             event.error
//         );


//         document.getElementById(
//             "micStatus"
//         ).textContent =
//             "🎤 Microphone error";
//     };


//     recognition.onend = () => {

//         isListening = false;

//         console.log(
//             "🎤 Listening stopped."
//         );

//     };


//     recognition.start();
// }
let recognition = null;

let isListening = false;

let currentAnswer = "";

let interviewEnded = false;

let isProcessingAnswer = false;

let currentAttempt = 0;

const MAX_ATTEMPTS = 2;

let speechSynthesisSupported = true;


// =========================================================
// PAGE LOAD
// =========================================================

document.addEventListener(
    "DOMContentLoaded",
    async () => {

        console.log("====================================");
        console.log("INTERVIEW PAGE LOADED");
        console.log("====================================");


        // =================================================
        // ELEMENTS
        // =================================================

        const questionElement =
            document.getElementById("question");

        const questionNumberElement =
            document.getElementById(
                "questionNumber"
            );

        const aiStatusElement =
            document.getElementById(
                "aiStatus"
            );

        const micStatusElement =
            document.getElementById(
                "micStatus"
            );

        const endButton =
            document.getElementById(
                "endInterviewButton"
            );


        // =================================================
        // CHECK REQUIRED ELEMENTS
        // =================================================

        if (!questionElement) {

            console.error(
                "Missing element: #question"
            );

            return;
        }


        if (!questionNumberElement) {

            console.error(
                "Missing element: #questionNumber"
            );

            return;
        }


        if (!aiStatusElement) {

            console.error(
                "Missing element: #aiStatus"
            );

            return;
        }


        if (!micStatusElement) {

            console.error(
                "Missing element: #micStatus"
            );

            return;
        }


        // =================================================
        // LOAD CANDIDATE SESSION
        // =================================================

        try {

            console.log(
                "Loading candidate session..."
            );


            const sessionResponse =
                await fetch(
                    "/session-data"
                );


            console.log(
                "Session status:",
                sessionResponse.status
            );


            if (!sessionResponse.ok) {

                throw new Error(
                    "Unable to load candidate session."
                );

            }


            const sessionData =
                await sessionResponse.json();


            console.log(
                "Session:",
                sessionData
            );


            // =================================================
            // SESSION CHECK
            // =================================================

            if (!sessionData.success) {

                console.warn(
                    "No valid candidate session."
                );


                window.location.href =
                    "/login";


                return;
            }


            // =================================================
            // CANDIDATE
            // =================================================

            const candidate =
                sessionData.candidate;


            console.log(
                "Interview candidate:",
                candidate
            );


            // =================================================
            // INITIAL UI
            // =================================================

            aiStatusElement.textContent =
                "AI Interviewer";


            questionElement.textContent =
                `Welcome ${cleanValue(
                    candidate.name,
                    "Candidate"
                )}.`;


            micStatusElement.textContent =
                "🔊 Preparing your interview...";


            // =================================================
            // SPEAK WELCOME MESSAGE
            // =================================================

            const welcomeMessage =
                `Welcome ${cleanValue(
                    candidate.name,
                    "Candidate"
                )}. Your AI interview is about to begin. Please answer each question clearly and naturally. Let's begin.`;


            await speakText(
                welcomeMessage
            );


            // =================================================
            // START INTERVIEW
            // =================================================

            if (!interviewEnded) {

                await startInterview();

            }

        }
        catch (error) {

            console.error(
                "Interview page error:",
                error
            );


            questionElement.textContent =
                "Unable to start the interview.";


            aiStatusElement.textContent =
                "Interview Error";


            micStatusElement.textContent =
                "Please try again.";

        }


        // =================================================
        // END INTERVIEW BUTTON
        // =================================================

        if (endButton) {

            endButton.addEventListener(
                "click",
                endInterview
            );

        }

    }
);


// =========================================================
// TEXT TO SPEECH
// =========================================================

function speakText(text) {

    return new Promise(
        (resolve) => {

            // ---------------------------------------------
            // CHECK SUPPORT
            // ---------------------------------------------

            if (
                !("speechSynthesis" in window)
            ) {

                console.warn(
                    "Speech synthesis is not supported."
                );

                speechSynthesisSupported =
                    false;

                resolve();

                return;
            }


            // ---------------------------------------------
            // STOP ANY PREVIOUS SPEECH
            // ---------------------------------------------

            window.speechSynthesis.cancel();


            // ---------------------------------------------
            // CREATE SPEECH
            // ---------------------------------------------

            const utterance =
                new SpeechSynthesisUtterance(
                    text
                );


            utterance.lang =
                "en-US";


            utterance.rate =
                0.95;


            utterance.pitch =
                1;


            utterance.volume =
                1;


            // ---------------------------------------------
            // SPEECH START
            // ---------------------------------------------

            utterance.onstart = () => {

                console.log(
                    "🔊 AI started speaking:"
                );

                console.log(
                    text
                );


                const aiStatusElement =
                    document.getElementById(
                        "aiStatus"
                    );


                const micStatusElement =
                    document.getElementById(
                        "micStatus"
                    );


                if (aiStatusElement) {

                    aiStatusElement.textContent =
                        "🔊 AI Interviewer speaking...";

                }


                if (micStatusElement) {

                    micStatusElement.textContent =
                        "🔊 Please listen to the question.";

                }

            };


            // ---------------------------------------------
            // SPEECH END
            // ---------------------------------------------

            utterance.onend = () => {

                console.log(
                    "🔊 AI finished speaking."
                );


                resolve();

            };


            // ---------------------------------------------
            // SPEECH ERROR
            // ---------------------------------------------

            utterance.onerror = (
                event
            ) => {

                console.error(
                    "TTS error:",
                    event.error
                );


                resolve();

            };


            // ---------------------------------------------
            // SPEAK
            // ---------------------------------------------

            window.speechSynthesis.speak(
                utterance
            );

        }
    );

}


// =========================================================
// END INTERVIEW
// =========================================================

function endInterview() {

    console.log(
        "Ending interview..."
    );


    interviewEnded = true;


    isProcessingAnswer = false;


    isListening = false;


    // =====================================================
    // STOP SPEECH
    // =====================================================

    if (
        "speechSynthesis" in window
    ) {

        window.speechSynthesis.cancel();

    }


    // =====================================================
    // STOP MICROPHONE
    // =====================================================

    if (recognition) {

        try {

            recognition.stop();

        }
        catch (error) {

            console.warn(
                "Unable to stop recognition:",
                error
            );

        }

    }


    // =====================================================
    // REDIRECT
    // =====================================================

    window.location.href =
        "/dashboard";

}


// =========================================================
// START INTERVIEW
// =========================================================

async function startInterview() {

    console.log("");
    console.log("====================================");
    console.log("STARTING FRONTEND INTERVIEW");
    console.log("====================================");


    const questionElement =
        document.getElementById(
            "question"
        );

    const questionNumberElement =
        document.getElementById(
            "questionNumber"
        );

    const aiStatusElement =
        document.getElementById(
            "aiStatus"
        );

    const micStatusElement =
        document.getElementById(
            "micStatus"
        );


    try {

        // =================================================
        // CALL FLASK
        // =================================================

        console.log(
            "Requesting first interview question..."
        );


        const response =
            await fetch(
                "/api/interview/start",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    }
                }
            );


        console.log(
            "Interview start status:",
            response.status
        );


        // =================================================
        // READ RESPONSE
        // =================================================

        const data =
            await response.json();


        console.log(
            "Interview start response:",
            data
        );


        // =================================================
        // CHECK RESPONSE
        // =================================================

        if (
            !response.ok ||
            !data.success
        ) {

            throw new Error(
                data.message ||
                "Unable to start interview."
            );

        }


        // =================================================
        // RESET
        // =================================================

        currentAnswer = "";

        interviewEnded = false;

        isProcessingAnswer = false;

        currentAttempt = 0;


        // =================================================
        // DISPLAY QUESTION NUMBER
        // =================================================

        questionNumberElement.textContent =
            data.question_number;


        // =================================================
        // DISPLAY QUESTION
        // =================================================

        questionElement.textContent =
            data.question;


        // =================================================
        // AI STATUS
        // =================================================

        aiStatusElement.textContent =
            "AI Interviewer";


        micStatusElement.textContent =
            "🔊 AI will ask the question...";


        console.log(
            "Question displayed:",
            data.question
        );


        // =================================================
        // SPEAK QUESTION
        // =================================================

        await speakText(
            data.question
        );


        // =================================================
        // START LISTENING
        // =================================================

        if (!interviewEnded) {

            setTimeout(
                () => {

                    startListening();

                },
                500
            );

        }

    }
    catch (error) {

        console.error(
            "Start interview error:",
            error
        );


        questionElement.textContent =
            "Unable to load interview question.";


        aiStatusElement.textContent =
            "Interview Error";


        micStatusElement.textContent =
            "Please try again.";

    }

}


// =========================================================
// START LISTENING
// =========================================================

function startListening() {

    console.log("");
    console.log("====================================");
    console.log("STARTING MICROPHONE");
    console.log("====================================");


    // =====================================================
    // CHECK INTERVIEW STATE
    // =====================================================

    if (interviewEnded) {

        console.log(
            "Interview has ended."
        );

        return;
    }


    if (isProcessingAnswer) {

        console.log(
            "Still processing previous answer."
        );

        return;
    }


    if (isListening) {

        console.log(
            "Microphone is already listening."
        );

        return;
    }


    // =====================================================
    // BROWSER SUPPORT
    // =====================================================

    const SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;


    if (!SpeechRecognition) {

        console.error(
            "Speech Recognition is not supported."
        );


        const micStatusElement =
            document.getElementById(
                "micStatus"
            );


        if (micStatusElement) {

            micStatusElement.textContent =
                "❌ Speech recognition is not supported. Please use Google Chrome.";

        }


        return;
    }


    // =====================================================
    // CREATE RECOGNITION
    // =====================================================

    recognition =
        new SpeechRecognition();


    // =====================================================
    // CONFIGURATION
    // =====================================================

    recognition.lang =
        "en-US";


    recognition.continuous =
        false;


    recognition.interimResults =
        false;


    // =====================================================
    // START EVENT
    // =====================================================

    recognition.onstart = () => {

        isListening = true;


        currentAnswer = "";


        console.log(
            "🎤 Candidate is speaking..."
        );


        console.log(
            "Attempt:",
            currentAttempt + 1,
            "/",
            MAX_ATTEMPTS
        );


        const micStatusElement =
            document.getElementById(
                "micStatus"
            );


        if (micStatusElement) {

            micStatusElement.textContent =
                `🎤 Listening... Attempt ${currentAttempt + 1} of ${MAX_ATTEMPTS}`;

        }

    };


    // =====================================================
    // SPEECH RESULT
    // =====================================================

    recognition.onresult = (
        event
    ) => {

        console.log(
            "Speech recognition result received."
        );


        // =================================================
        // GET ANSWER
        // =================================================

        const answer =
            event.results[0][0].transcript
                .trim();


        currentAnswer =
            answer;


        console.log("");
        console.log("====================================");
        console.log("CANDIDATE ANSWER");
        console.log("====================================");

        console.log(
            currentAnswer
        );

        console.log("====================================");


        // =================================================
        // EMPTY ANSWER
        // =================================================

        if (!currentAnswer) {

            console.warn(
                "Empty answer received."
            );

            handleNoAnswer();

            return;
        }


        // =================================================
        // SHOW ANSWER RECEIVED
        // =================================================

        const micStatusElement =
            document.getElementById(
                "micStatus"
            );


        if (micStatusElement) {

            micStatusElement.textContent =
                "✅ Answer received. AI is processing...";

        }


        // =================================================
        // SEND ANSWER
        // =================================================

        submitAnswer(
            currentAnswer
        );

    };


    // =====================================================
    // ERROR
    // =====================================================

    recognition.onerror = (
        event
    ) => {

        console.error(
            "Speech recognition error:",
            event.error
        );


        isListening = false;


        // -------------------------------------------------
        // NO SPEECH
        // -------------------------------------------------

        if (
            event.error ===
            "no-speech"
        ) {

            console.log(
                "No speech detected."
            );


            handleNoAnswer();


            return;
        }


        // -------------------------------------------------
        // PERMISSION ERROR
        // -------------------------------------------------

        if (
            event.error ===
            "not-allowed"
        ) {

            const micStatusElement =
                document.getElementById(
                    "micStatus"
                );


            if (micStatusElement) {

                micStatusElement.textContent =
                    "❌ Microphone permission denied.";

            }


            return;
        }


        // -------------------------------------------------
        // MICROPHONE ERROR
        // -------------------------------------------------

        if (
            event.error ===
            "audio-capture"
        ) {

            const micStatusElement =
                document.getElementById(
                    "micStatus"
                );


            if (micStatusElement) {

                micStatusElement.textContent =
                    "❌ Microphone could not be accessed.";

            }


            return;
        }


        // -------------------------------------------------
        // OTHER ERROR
        // -------------------------------------------------

        const micStatusElement =
            document.getElementById(
                "micStatus"
            );


        if (micStatusElement) {

            micStatusElement.textContent =
                "❌ Microphone error: " +
                event.error;

        }

    };


    // =====================================================
    // RECOGNITION END
    // =====================================================

    recognition.onend = () => {

        isListening = false;


        console.log(
            "🎤 Listening stopped."
        );


        // =================================================
        // ANSWER WAS RECEIVED
        // =================================================

        if (currentAnswer) {

            console.log(
                "Answer captured successfully."
            );


            return;
        }


        // =================================================
        // NO ANSWER
        // =================================================

        console.log(
            "No answer captured."
        );


        handleNoAnswer();

    };


    // =====================================================
    // START RECOGNITION
    // =====================================================

    try {

        recognition.start();

    }
    catch (error) {

        console.error(
            "Unable to start speech recognition:",
            error
        );


        isListening = false;

    }

}


// =========================================================
// HANDLE NO ANSWER
// =========================================================

function handleNoAnswer() {

    if (interviewEnded) {

        return;
    }


    if (isProcessingAnswer) {

        return;
    }


    // =====================================================
    // CURRENT ATTEMPT
    // =====================================================

    console.log("");
    console.log("====================================");
    console.log("NO ANSWER DETECTED");
    console.log("====================================");


    console.log(
        "Current attempt:",
        currentAttempt + 1
    );


    // =====================================================
    // ATTEMPT 1 FAILED
    // =====================================================

    if (
        currentAttempt <
        MAX_ATTEMPTS - 1
    ) {

        currentAttempt++;


        console.log(
            "Retrying microphone..."
        );


        const micStatusElement =
            document.getElementById(
                "micStatus"
            );


        if (micStatusElement) {

            micStatusElement.textContent =
                "🎤 No answer detected. Please try again.";

        }


        // -------------------------------------------------
        // SPEAK RETRY MESSAGE
        // -------------------------------------------------

        speakText(
            "I could not hear your answer. Please try again."
        )
        .then(
            () => {

                if (interviewEnded) {

                    return;
                }


                setTimeout(
                    () => {

                        startListening();

                    },
                    500
                );

            }
        );


        return;
    }


    // =====================================================
    // ATTEMPT 2 FAILED
    // =====================================================

    console.log(
        "Maximum attempts reached."
    );


    currentAttempt = 0;


    const micStatusElement =
        document.getElementById(
            "micStatus"
        );


    if (micStatusElement) {

        micStatusElement.textContent =
            "No answer detected twice. Moving to the next question...";

    }


    // =====================================================
    // MOVE TO NEXT QUESTION
    // =====================================================

    submitAnswer(
        "No answer provided."
    );

}


// =========================================================
// SEND ANSWER TO FLASK
// =========================================================

async function submitAnswer(
    answer
) {

    // =====================================================
    // PREVENT DUPLICATE REQUESTS
    // =====================================================

    if (isProcessingAnswer) {

        console.warn(
            "Answer is already being processed."
        );

        return;
    }


    isProcessingAnswer = true;


    // =====================================================
    // STOP RECOGNITION
    // =====================================================

    if (
        recognition &&
        isListening
    ) {

        try {

            recognition.stop();

        }
        catch (error) {

            console.warn(
                "Recognition already stopped."
            );

        }

    }


    console.log("");
    console.log("====================================");
    console.log("SENDING ANSWER TO FLASK");
    console.log("====================================");


    console.log(
        "Answer:",
        answer
    );


    const questionElement =
        document.getElementById(
            "question"
        );

    const questionNumberElement =
        document.getElementById(
            "questionNumber"
        );

    const aiStatusElement =
        document.getElementById(
            "aiStatus"
        );

    const micStatusElement =
        document.getElementById(
            "micStatus"
        );


    try {

        // =================================================
        // SHOW PROCESSING
        // =================================================

        aiStatusElement.textContent =
            "AI is thinking...";


        micStatusElement.textContent =
            "🤖 Processing your answer...";


        // =================================================
        // SEND TO FLASK
        // =================================================

        const response =
            await fetch(
                "/api/interview/answer",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        answer:
                            answer

                    })
                }
            );


        console.log(
            "Answer API status:",
            response.status
        );


        // =================================================
        // READ RESPONSE
        // =================================================

        const data =
            await response.json();


        console.log(
            "Answer API response:",
            data
        );


        // =================================================
        // CHECK RESPONSE
        // =================================================

        if (
            !response.ok ||
            !data.success
        ) {

            throw new Error(
                data.message ||
                "Unable to process answer."
            );

        }


        // =================================================
        // INTERVIEW COMPLETE
        // =================================================

        if (
            data.interview_complete
        ) {

            interviewEnded = true;


            questionElement.textContent =
                "Interview completed. Thank you!";


            questionNumberElement.textContent =
                data.total_questions ||
                "10";


            aiStatusElement.textContent =
                "Interview Complete";


            micStatusElement.textContent =
                "Generating your interview report...";


            // ---------------------------------------------
            // SPEAK COMPLETION
            // ---------------------------------------------

            await speakText(
                "The interview is now complete. Thank you for your time."
            );


            console.log(
                "===================================="
            );

            console.log(
                "INTERVIEW COMPLETED"
            );

            console.log(
                "===================================="
            );


            return;
        }


        // =================================================
        // RESET ATTEMPT FOR NEW QUESTION
        // =================================================

        currentAttempt = 0;

        currentAnswer = "";


        // =================================================
        // DISPLAY NEXT QUESTION NUMBER
        // =================================================

        questionNumberElement.textContent =
            data.question_number;


        // =================================================
        // DISPLAY NEXT QUESTION
        // =================================================

        questionElement.textContent =
            data.question;


        // =================================================
        // AI STATUS
        // =================================================

        aiStatusElement.textContent =
            "AI Interviewer";


        micStatusElement.textContent =
            "🔊 AI will ask the next question...";


        console.log("");
        console.log("====================================");
        console.log("NEXT QUESTION");
        console.log("====================================");


        console.log(
            "Question number:",
            data.question_number
        );


        console.log(
            "Question:",
            data.question
        );


        // =================================================
        // SPEAK NEXT QUESTION
        // =================================================

        await speakText(
            data.question
        );


        // =================================================
        // START MICROPHONE
        // =================================================

        if (!interviewEnded) {

            setTimeout(
                () => {

                    isProcessingAnswer =
                        false;


                    startListening();

                },
                500
            );

        }

    }
    catch (error) {

        console.error(
            "Submit answer error:",
            error
        );


        aiStatusElement.textContent =
            "Interview Error";


        micStatusElement.textContent =
            "❌ Unable to process your answer. Please try again.";


        // Allow another attempt

        isProcessingAnswer =
            false;

    }

}


// =========================================================
// CLEAN VALUE
// =========================================================

function cleanValue(
    value,
    fallback = ""
) {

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