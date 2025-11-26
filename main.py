import pyaudio
import speech_recognition as sr
from speech_recognition import Recognizer, AudioData

def record_audio(duration=10, rate=16000):
    p = pyaudio.PyAudio()
    format = pyaudio.paInt16
    channels = 1
    frames_per_buffer = 1024

    stream = p.open(format=format, channels=channels, rate=rate,
                    input=True, frames_per_buffer=frames_per_buffer)

    print('Recording.........')
    frames = []

    for _ in range(int(rate / frames_per_buffer * duration)):
        data = stream.read(frames_per_buffer)
        frames.append(data)

    print('Recording finished')
    stream.stop_stream()
    stream.close()

    sample_width = p.get_sample_size(format)
    p.terminate()

    audio_data = b''.join(frames)
    return AudioData(audio_data, rate, sample_width)


def transcribe_audio(audio_data, language='en-GB'):
    recognizer = Recognizer()

    try:
        text = recognizer.recognize_google(audio_data, language=language)
        return text
    except sr.UnknownValueError:
        return "Could not understand audio"
    except sr.RequestError as e:
        return f"Could not request results; {e}"


def main():
    audiodata = record_audio(duration=10)

    transcription = transcribe_audio(audiodata)
    print("Transcription:", transcription)


if __name__ == "__main__":
    main()
