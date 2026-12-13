import os
import time
import shutil

import whisper
import sounddevice as sd
from scipy.io.wavfile import write
from gtts import gTTS
import pygame

import numpy as np
# ============================================================
# FFMPEG CONFIGURATION
# ============================================================

FFMPEG_BIN = (
    r"C:\Users\rudh7\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.0-full_build\bin"
)


# ============================================================
# ADD FFMPEG TO PATH
# ============================================================

os.environ["PATH"] = (
    FFMPEG_BIN
    + os.pathsep
    + os.environ.get("PATH", "")
)


# ============================================================
# CHECK FFMPEG
# ============================================================

print("\n==========================================")
print("CHECKING FFMPEG")
print("==========================================")

ffmpeg_path = shutil.which("ffmpeg")

print("FFmpeg found at:")
print(ffmpeg_path)

if not ffmpeg_path:

    raise RuntimeError(
        "\nFFmpeg could not be found by Python.\n"
        "Check the FFMPEG_BIN path."
    )

print("FFmpeg is working correctly.")


# ============================================================
# CONFIGURATION
# ============================================================

# SAMPLE_RATE = 16000

# RECORD_SECONDS = 15
# SILENCE_SECONDS = 4
# AUDIO_FILE = "candidate_answer.wav"

# TTS_FILE = "ai_question.mp3"

SAMPLE_RATE = 16000

# Check microphone every 0.2 seconds
CHUNK_DURATION = 0.2

# Stop after 4 seconds of continuous silence
SILENCE_DURATION = 4.0

# Minimum volume considered as speech
SILENCE_THRESHOLD = 0.01

# Emergency limit: 5 minutes
# Normal interview answers can be any length.
SAFETY_MAX_SECONDS = 300

AUDIO_FILE = "candidate_answer.wav"
TTS_FILE = "ai_question.mp3"
# ============================================================
# INITIALIZE PYGAME
# ============================================================

print("\n==========================================")
print("INITIALIZING AUDIO")
print("==========================================")

try:

    pygame.mixer.init()

    print("Audio system initialized successfully.")

except Exception as e:

    print("Audio initialization failed.")

    print(e)

    raise


# ============================================================
# LOAD WHISPER
# ============================================================

print("\n==========================================")
print("LOADING WHISPER")
print("==========================================")

print("Loading Whisper base model...")

try:

    whisper_model = whisper.load_model("base")

    print("Whisper loaded successfully.")

except Exception as e:

    print("\nWHISPER LOAD ERROR:")
    print(e)

    raise


# ============================================================
# TEXT TO SPEECH
# ============================================================

def speak(text):

    print("\n==========================================")
    print("AI SPEAKING")
    print("==========================================")

    print(text)

    try:

        # ----------------------------------------------------
        # Stop previous audio
        # ----------------------------------------------------

        if pygame.mixer.music.get_busy():

            pygame.mixer.music.stop()


        # ----------------------------------------------------
        # Remove old TTS file
        # ----------------------------------------------------

        if os.path.exists(TTS_FILE):

            try:

                os.remove(TTS_FILE)

            except PermissionError:

                time.sleep(0.5)

                os.remove(TTS_FILE)


        # ----------------------------------------------------
        # Generate speech
        # ----------------------------------------------------

        print("\nGenerating speech...")

        tts = gTTS(
            text=text,
            lang="en",
            slow=False
        )

        tts.save(TTS_FILE)

        print("Speech generated successfully.")


        # ----------------------------------------------------
        # Play speech
        # ----------------------------------------------------

        print("🔊 Playing AI voice...")

        pygame.mixer.music.load(TTS_FILE)

        pygame.mixer.music.play()


        # ----------------------------------------------------
        # Wait until speech finishes
        # ----------------------------------------------------

        while pygame.mixer.music.get_busy():

            time.sleep(0.1)


        print("AI finished speaking.")


        # ----------------------------------------------------
        # Stop and unload
        # ----------------------------------------------------

        pygame.mixer.music.stop()

        try:

            pygame.mixer.music.unload()

        except Exception:

            pass


        # ----------------------------------------------------
        # Remove temporary MP3
        # ----------------------------------------------------

        if os.path.exists(TTS_FILE):

            try:

                os.remove(TTS_FILE)

            except PermissionError:

                pass


        return True


    except Exception as e:

        print("\n==========================================")
        print("TTS ERROR")
        print("==========================================")

        print(e)

        return False

def record_audio():

    print("\n==========================================")
    print("🎤 CANDIDATE SPEAKING")
    print("==========================================")

    print("Start speaking...")
    print("You can speak for as long as you need.")
    print("Recording will stop after 4 seconds of silence.")

    audio_chunks = []

    speech_started = False
    silence_time = 0.0
    total_time = 0.0

    chunk_samples = int(
        SAMPLE_RATE * CHUNK_DURATION
    )

    try:

        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32"
        ) as stream:

            while True:

                # ------------------------------------------------
                # Record small chunk
                # ------------------------------------------------

                audio_chunk, overflowed = stream.read(
                    chunk_samples
                )

                audio_chunk = audio_chunk.copy()

                audio_chunks.append(audio_chunk)

                # ------------------------------------------------
                # Calculate volume
                # ------------------------------------------------

                volume = np.sqrt(
                    np.mean(
                        np.square(audio_chunk)
                    )
                )

                # ------------------------------------------------
                # Check whether candidate is speaking
                # ------------------------------------------------

                if volume > SILENCE_THRESHOLD:

                    # Candidate is speaking
                    speech_started = True

                    silence_time = 0.0

                    print(
                        "🎤 Speaking...",
                        end="\r"
                    )

                else:

                    # ------------------------------------------------
                    # Silence detected
                    # ------------------------------------------------

                    if speech_started:

                        silence_time += CHUNK_DURATION

                        print(
                            f"🔇 Silence: "
                            f"{silence_time:.1f}s / "
                            f"{SILENCE_DURATION}s",
                            end="\r"
                        )

                        # ------------------------------------------------
                        # 4 seconds silence
                        # ------------------------------------------------

                        if silence_time >= SILENCE_DURATION:

                            print(
                                "\n\nCandidate stopped speaking."
                            )

                            break

                # ------------------------------------------------
                # Safety limit
                # ------------------------------------------------

                total_time += CHUNK_DURATION

                if total_time >= SAFETY_MAX_SECONDS:

                    print(
                        "\n\nSafety recording limit reached."
                    )

                    break


        # ========================================================
        # CHECK WHETHER SPEECH WAS DETECTED
        # ========================================================

        if not speech_started:

            print(
                "\nNo speech detected."
            )

            return False


        # ========================================================
        # COMBINE AUDIO
        # ========================================================

        audio = np.concatenate(
            audio_chunks,
            axis=0
        )


        # ========================================================
        # SAVE WAV
        # ========================================================

        write(
            AUDIO_FILE,
            SAMPLE_RATE,
            audio
        )

        print(
            "\nAudio saved:"
        )

        print(
            os.path.abspath(AUDIO_FILE)
        )

        return True


    except Exception as e:

        print("\n==========================================")
        print("MICROPHONE ERROR")
        print("==========================================")

        print(e)

        return False

# ============================================================
# SPEECH TO TEXT
# ============================================================

def listen_to_candidate():

    success = record_audio()

    if not success:

        return ""

    if not os.path.exists(AUDIO_FILE):

        print("\nAudio file was not created.")

        return ""


    print("\n==========================================")
    print("TRANSCRIBING WITH WHISPER")
    print("==========================================")


    try:

        result = whisper_model.transcribe(
            AUDIO_FILE,
            language="en",
            fp16=False
        )


        # ----------------------------------------------------
        # Extract text
        # ----------------------------------------------------

        answer = result["text"].strip()

        print(answer)
        return answer


    except Exception as e:

        print(e)

        return ""


# ============================================================
# CLEANUP
# ============================================================

def cleanup_audio():

    print("\nCleaning temporary audio files...")


    # --------------------------------------------------------
    # Candidate WAV
    # --------------------------------------------------------

    try:

        if os.path.exists(AUDIO_FILE):

            os.remove(AUDIO_FILE)

            print(
                f"Deleted: {AUDIO_FILE}"
            )

    except Exception as e:

        print(
            f"Could not delete {AUDIO_FILE}: {e}"
        )


    # --------------------------------------------------------
    # AI MP3
    # --------------------------------------------------------

    try:

        if os.path.exists(TTS_FILE):

            os.remove(TTS_FILE)

            print(
                f"Deleted: {TTS_FILE}"
            )

    except Exception as e:

        print(
            f"Could not delete {TTS_FILE}: {e}"
        )


