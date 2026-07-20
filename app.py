!pip install google-genai gradio SpeechRecognition gTTs pydub
import gradio as gr
from google import genai
import speech_recognition as sr
from gtts import gTTS
import tempfile

client=genai.Client(api_key="")

def speech_to_text(audio):
  recognizer = sr.Recognizer() # Corrected typo: Recongizer -> Recognizer

  with sr.AudioFile(audio) as source:
    audio_data = recognizer.record(source)
    try:
      return recognizer.recognize_google(audio_data)
    except:
      return "Sorry, I couldn't understand."

def ask_gemini(text):
  response = client.models.generate_content(
      model="gemini-2.5-flash",
      contents=text
  )
  return response.text

def text_to_speech(text):
    path= tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
    tts = gTTS(text) # Moved initialization before saving
    tts.save(path)
    return path

def voice_assistant(audio):
  user_text = speech_to_text(audio)
  ai_reply= ask_gemini(user_text)
  voice_reply = text_to_speech(ai_reply)
  return user_text, ai_reply, voice_reply # Corrected 'voice' to 'voice_reply'

demo=gr.Interface(
    fn=voice_assistant,
    inputs=gr.Audio(type="filepath", label="speak"),
    outputs=[
        gr.Textbox(label="you said"),
        gr.Textbox(label="gemini"),
        gr.Audio(label="voice response")
    ],
    title="simple ai voice assistant"
)

demo.launch(debug=True,share=True)
