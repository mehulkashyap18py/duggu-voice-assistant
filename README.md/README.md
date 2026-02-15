\# Duggu Voice Assistant 🎤🤖



Duggu is a Python-based desktop \*\*AI Voice Assistant\*\* with a clean \*\*Tkinter GUI\*\*, speech recognition, and voice responses. It can listen for wake words, understand user commands, and perform tasks like opening websites, answering questions, and interacting with the system.



This project was built to practice \*\*Python, GUI development, speech processing, and basic AI integration\*\*, and it is packaged as a \*\*Windows desktop application (.exe)\*\* using PyInstaller.



---



\##  Features



\*  Voice-based interaction (wake word supported)

\*  Speech recognition using \*\*Vosk\*\* (offline capable)

\*  Text-to-speech responses using \*\*pyttsx3\*\*

\*  Modern floating GUI built with \*\*Tkinter\*\*

\*  Draggable mic-style interface

\*  Live clock and status updates

\*  Converted into a standalone \*\*Windows EXE\*\*

\*  Modular code structure (`main.py`, `gui.py`)



---
HEAD
Screenshots

Main Interface
![Duggu GUI](screenshots/gui.png)

46ab039 (Initial clean commit (source code only))



\##  Tech Stack



\* \*\*Language:\*\* Python 3

\* \*\*GUI:\*\* Tkinter

\* \*\*Speech Recognition:\*\* Vosk, SpeechRecognition

\* \*\*Audio Handling:\*\* sounddevice

\* \*\*Text-to-Speech:\*\* pyttsx3

\* \*\*Image Handling:\*\* Pillow (PIL)

\* \*\*Packaging:\*\* PyInstaller



---



\##  Project Structure



```

Duggu-Voice-Assistant/

│

├── gui.py                  # GUI interface

├── main.py                 # Core voice assistant logic

├── requirements.txt        # Project dependencies

├── mic.png                 # Mic icon used in GUI

├── bg.png                  # Background image

├── mic.ico                 # App icon (Windows)

├── vosk-model-small-en-us-0.15/  # Speech recognition model

└── README.md               # Project documentation

```



---



\##  How to Run (Developer Mode)



1\. Clone the repository



&nbsp;  ```bash

&nbsp;  git clone https://github.com/your-username/duggu-voice-assistant.git

&nbsp;  cd duggu-voice-assistant

&nbsp;  ```



2\. Install dependencies



&nbsp;  ```bash

&nbsp;  pip install -r requirements.txt

&nbsp;  ```



3\. Run the app



&nbsp;  ```bash

&nbsp;  python gui.py

&nbsp;  ```



---



\##  Create Windows Desktop App (.exe)



The app is packaged using \*\*PyInstaller\*\*:



```powershell

pyinstaller --onefile --windowed --icon=mic.ico --name Duggu --collect-all vosk --collect-all sounddevice --collect-all speech\_recognition --add-data "vosk-model-small-en-us-0.15;vosk-model-small-en-us-0.15" --add-data "mic.png;." --add-data "bg.png;." gui.py

```



The final executable will be available inside the `dist/` folder.



---



\##  Learning Outcomes



\* Building real-world Python desktop applications

\* Working with speech recognition and audio processing

\* Handling resources in packaged applications

\* Creating professional GUI layouts with Tkinter

\* Preparing projects for internships and portfolios



---



\##  Future Improvements



\* Add AI/ML-based intent detection

\* Integrate OpenAI / LLM support

\* System tray support

HEAD
\* Auto-start with Windows

 46ab039 (Initial clean commit (source code only))
\* Better animations and themes



---



\##  Author



\*\*Mehul Kashyap\*\*

Python Developer | AI \& ML Enthusiast



---



&nbsp;If you like this project, consider giving it a star!



