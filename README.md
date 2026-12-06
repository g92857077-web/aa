# Focus & Wellness

A small Kivy app for focus sessions, mindful breathing, and eye-rest reminders. The Android app entry point is `main.py`.

## Features

- Focus, break, and meditation timers
- Pause, resume, and reset controls
- Optional two-tone completion chime
- Animated breathing guide
- Optional eye-rest reminders every 20 minutes

## Run locally

Use Python 3. Install Kivy, then run:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Build an Android APK

This project uses Buildozer. A Linux environment (or WSL2 on Windows) is recommended.

```bash
python -m pip install --upgrade pip
python -m pip install buildozer Cython
buildozer android debug
```

The APK is created in the `bin/` directory. The first build downloads the Android build dependencies and can take a while.

## Upload to GitHub

1. Create a new empty repository on GitHub.
2. Extract this project ZIP.
3. Open the repository page and choose **Add file → Upload files**.
4. Upload the contents of this folder (including `main.py`, `buildozer.spec`, and `.gitignore`).
5. Commit the upload.

Do not upload generated folders such as `.buildozer/` or `bin/`; they are excluded by `.gitignore`.

## Project layout

```text
focus-wellness-github/
├── main.py
├── buildozer.spec
├── requirements.txt
├── README.md
└── .gitignore
```

## Notes

- `main.py` is based on the Android/Kivy prototype supplied for this project.
- The Buildozer configuration is set for portrait Android builds, Android API 33, and minimum API 21.
- The package identifier is currently `org.example.focuswellness`. Change `package.domain` to a domain you control before publishing a public app.
