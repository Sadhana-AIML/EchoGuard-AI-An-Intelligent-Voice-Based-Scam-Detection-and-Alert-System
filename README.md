# EchoGuard AI — College Project Prototype

## What it does
- Accepts a short audio recording and transcribes it using Whisper Tiny.
- Checks the transcript for common warning patterns (urgency, money requests, OTP/password requests, threats, suspicious links/prizes).
- Displays a LOW / MEDIUM / HIGH risk indication and safety guidance.
- Also includes a text-only test tab for a reliable demo if audio setup is slow.

## Run in Google Colab (recommended if VS Code is not working)
1. Open https://colab.research.google.com/
2. Choose **New notebook**.
3. In the first cell run: `!pip -q install gradio transformers torch librosa soundfile`
4. In the next cell, upload `app.py` from this ZIP using the Files panel, or paste its contents into a cell with `%%writefile app.py`.
5. Run: `!python app.py`
6. Wait for the Gradio public link printed in the output and open it in Chrome.

The first audio analysis may take a few minutes because the speech model downloads. If audio is slow, demonstrate the Text analysis tab.

## Important
This is a student demonstration prototype, not a production security tool. The risk score is based on a small set of text patterns and is not a scientifically validated probability. Never share real OTPs, passwords, PINs or banking details in a demo.
