import re
import gradio as gr
from transformers import pipeline

# Educational prototype: keyword-based risk scoring, not a definitive scam detector.
ASR_MODEL = "openai/whisper-tiny.en"
asr = None

def load_asr():
    global asr
    if asr is None:
        asr = pipeline("automatic-speech-recognition", model=ASR_MODEL)
    return asr

RISK_PATTERNS = {
    "Urgent pressure": [r"\bimmediately\b", r"\burgent\b", r"\bright now\b", r"\bwithin .* minutes?\b"],
    "Requests for money": [r"\btransfer money\b", r"\bsend money\b", r"\bpay now\b", r"\bpayment\b", r"\bdeposit\b"],
    "Sensitive information": [r"\botp\b", r"\bone[- ]time password\b", r"\bpassword\b", r"\bpin\b", r"\bcvv\b", r"\bcard number\b"],
    "Threats or account scare": [r"\baccount will be blocked\b", r"\baccount suspended\b", r"\barrest\b", r"\bpolice case\b"],
    "Suspicious links/prizes": [r"\bclick this link\b", r"\bclaim your prize\b", r"\byou have won\b", r"\bverify your account\b"],
}

def analyse_text(text):
    text = (text or "").strip()
    if not text:
        return "Please enter text or upload a clear audio recording.", "", ""
    lowered = text.lower()
    found = []
    score = 0
    for label, patterns in RISK_PATTERNS.items():
        if any(re.search(pattern, lowered) for pattern in patterns):
            found.append(label)
            score += 1

    if score == 0:
        level = "LOW RISK"
        advice = "No listed warning pattern was detected. Stay cautious and verify the caller independently."
    elif score <= 2:
        level = "MEDIUM RISK"
        advice = "Some warning patterns were detected. Do not share personal details; verify using an official contact number."
    else:
        level = "HIGH RISK"
        advice = "Several warning patterns were detected. Do not share OTPs, passwords, PINs or payment details. Contact the organisation through its official website or app."

    reasons = "\n".join(f"• {item}" for item in found) if found else "• No matching warning patterns found"
    report = f"### {level}\n\n**Warning signs:**\n{reasons}\n\n**Safety advice:** {advice}"
    return report, text, f"Prototype score: {score}/5"

def analyse_audio(audio_path):
    if not audio_path:
        return "Please upload an audio file first.", "", ""
    try:
        recognizer = load_asr()
        result = recognizer(audio_path)
        transcript = result.get("text", "").strip()
        if not transcript:
            return "Could not recognise speech. Try a clearer recording.", "", ""
        report, transcript, score = analyse_text(transcript)
        return report, transcript, score
    except Exception as exc:
        return f"Audio processing failed: {exc}\n\nYou can still test the text analyser below.", "", ""

with gr.Blocks(title="EchoGuard AI") as demo:
    gr.Markdown("# 🛡️ EchoGuard AI\n### Intelligent Voice-Based Scam Warning Prototype\nUpload a short voice recording or paste a transcript to check for common scam warning signs.")
    with gr.Tab("🎙️ Audio analysis"):
        audio = gr.Audio(type="filepath", label="Upload voice recording")
        audio_btn = gr.Button("Analyse audio", variant="primary")
        audio_report = gr.Markdown()
        transcript_out = gr.Textbox(label="Detected transcript", lines=4)
        audio_score = gr.Textbox(label="Prototype score")
        audio_btn.click(analyse_audio, inputs=audio, outputs=[audio_report, transcript_out, audio_score])
    with gr.Tab("⌨️ Text analysis"):
        text_in = gr.Textbox(label="Paste call/message transcript", lines=5, placeholder="Example: Your bank account will be blocked. Share your OTP immediately.")
        text_btn = gr.Button("Check warning signs", variant="primary")
        text_report = gr.Markdown()
        text_copy = gr.Textbox(label="Text analysed", lines=3)
        text_score = gr.Textbox(label="Prototype score")
        text_btn.click(analyse_text, inputs=text_in, outputs=[text_report, text_copy, text_score])
    gr.Markdown("---\n**Disclaimer:** This is an academic prototype using speech recognition and rule-based warning patterns. It may miss scams or flag harmless messages. It does not verify callers or determine whether a message is genuinely fraudulent.")

if __name__ == "__main__":
    demo.launch(share=True)
