# 📞 Call It — ADB Call Trigger

A local Streamlit app that triggers phone calls on your Android phone straight from your PC using wireless ADB. Load contacts from a CSV, click to call, and track every lead with status and remarks.

Built with **Python, Streamlit and ADB**.

## 🎯 Features

- Reads contacts from a CSV file
- One-click calling via wireless ADB (no cable after setup)
- Status tracking per contact: **Follow Up** / **Not Interested** (stored in `st.session_state`)
- Per-contact remarks
- Export the updated contact list back to CSV
- Custom dark UI with black, coral, orange and purple theme
- `run.bat` script that switches the phone to wireless mode and launches the app
- 100% local, no data leaves your machine

## 🛠️ Tech Stack

- Python 3.x
- Streamlit
- Android Debug Bridge (ADB) via `subprocess`

## ✅ Prerequisites

- Android phone with **Developer options** and **USB debugging** enabled
- PC and phone on the same Wi-Fi network
- [ADB (Platform Tools)](https://developer.android.com/tools/releases/platform-tools) installed and added to PATH
- A USB cable for the one-time wireless switch

## 🚀 Installation

```bash
git clone https://github.com/devyansh-pathak/caller.git
cd caller
pip install -r requirements.txt
```

## ▶️ Usage

**Quick start (Windows):** connect your phone via USB and double-click `run.bat`. It will:

1. Wait for you to plug in the phone
2. Switch the phone to wireless mode (`adb tcpip 5555`)
3. Reconnect over Wi-Fi and launch the app

You can then unplug the cable.

**Manual start:**

```bash
adb tcpip 5555
adb connect <phone-ip>:5555
streamlit run app.py
```

Then:

1. Load your contacts CSV in the app
2. Click a contact's call button, the call starts on your phone
3. Mark the status, add remarks and export the CSV when done

## ⚙️ How It Works

1. Streamlit loads contacts from the CSV into a table
2. Clicking **Call** sends an ADB command to the phone through `subprocess`
3. The phone dials the number
4. Status and remarks are kept in `st.session_state` and can be exported to CSV

## 📁 Project Structure

```
caller/
├── app.py            # Entry point
├── ui.py             # Streamlit UI and theme
├── call.py           # ADB call logic
├── data.py           # Contact loading and export
├── requirements.txt
└── run.bat           # ADB reconnect + app launcher
```

## ⚠️ Notes

- Works only locally, the PC and phone must stay on the same network
- Session data resets on refresh, so export your CSV before closing
- Use only for contacts who expect your calls

## 🔮 Future Improvements

- Persistent storage instead of session-only state
- Call logs and duration tracking
- Search and filter by status

## 👤 Author

**Devyansh** — [GitHub](https://github.com/devyansh-pathak) · [LinkedIn](https://www.linkedin.com/in/devyansh-pathak-41451836b/)