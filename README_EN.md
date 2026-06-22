# XueFeng Agent Pro

[中文](README.md) | ![License](https://img.shields.io/badge/license-AGPL--3.0-blue) ![Python](https://img.shields.io/badge/python-3.10+-green) ![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-lightgrey)

AI-powered college admission counselor for Chinese students. Provides personalized admission strategies, university recommendations, and career analysis.

> This project is built on top of [xuefeng-agent](https://github.com/ziqihe10-droid/xuefeng-agent), adding Pro features and bug fixes.

![demo](demo-preview.gif)

## Features

### Core
- **Smart Admission Recommendations**: Automatically generates Rush/Match/Safety school lists based on province, rank, and score
- **Local Database**: 420K+ admission records across 31 provinces (2024 data)
- **Web Search**: MiMo-powered search engine for latest cutoff scores, campus info, and employment data
- **Multi-Model Support**: 17 AI providers including DeepSeek, Qwen, GLM, Kimi, MiMo, OpenAI, etc.
- **Dual Mode**: Admission counseling mode + Entertainment mode (Zhang Xuefeng persona)

### Pro Additions
- **Desktop App**: Standalone .exe via pywebview, no Python installation needed
- **3-Path Concurrent Search**: Verify DB schools + supplement latest data + industry trends
- **Streaming Format Rendering**: Real-time display with proper separators, numbering, and lists
- **Provider Presets**: One-click switching between 17 AI providers with auto-filled configs
- **Export Chat**: Copy conversation to clipboard as plain text
- **Apple-Style UI**: Glassmorphism, dark mode, rounded corners

### Bug Fixes (vs Original)
- Fixed `rank>100` filtering out top-tier schools
- Fixed `query_db` column names mismatching database schema
- Fixed score-based fallback query range overlap
- Fixed bare `except` swallowing all exceptions
- Fixed rank regex matching scores incorrectly
- Fixed gz decompression missing error handling

## Installation

### Option 1: Download .exe (Recommended)

1. Download `雪峰AgentPro.exe` from [Releases](../../releases)
2. Double-click to run (first launch decompresses database, ~2-3 seconds)
3. Enter your AI provider API Key in Settings

### Option 2: Run from Source

```bash
git clone https://github.com/ziqihe10-droid/xuefeng-agent-pro.git
cd xuefeng-agent-pro

pip install pywebview

python app.py
```

### Option 3: Build .exe

```bash
pip install pywebview pyinstaller

python build_desktop.py

# Output: dist/雪峰AgentPro.exe
```

## Usage

1. Launch the app, click **API Settings** in the top-right corner
2. Select your AI provider (DeepSeek recommended) and enter your API Key
3. (Optional) Enter MiMo Search Key to enable web search
4. Type your exam info in the input box, e.g.:
   - "Sichuan, science, rank 12000, want to study computer science"
   - "Zhejiang, 630 points, physics/chemistry/biology, interested in electrical engineering"
5. AI will query the database and provide Rush/Match/Safety recommendations

## Project Structure

```
xuefeng-agent-pro/
├── app.py                  # Desktop app entry point
├── server.py               # HTTP server + API endpoints
├── index.html              # Frontend (single file)
├── app.manifest            # Windows manifest
├── build_desktop.py        # Build script for .exe
├── requirements-desktop.txt
├── admission_clean.db.gz   # Admission database (compressed)
├── favicon.ico             # App icon
├── img_suit.png            # Avatar (counseling mode)
├── img_scifi.png           # Avatar (entertainment mode)
├── LICENSE
├── examples/
│   └── demo_conversation.md
└── tools/                  # Data processing (for developers)
    ├── clean_data.py
    └── rebuild_db.py
```

## Tech Stack

- **Backend**: Python 3.10+, stdlib only (sqlite3, http.server)
- **Frontend**: Single-file HTML + CSS + JS, no framework
- **Desktop**: pywebview (native system WebView)
- **Packaging**: PyInstaller
- **Database**: SQLite, 420K+ national admission records

## Acknowledgments

- Original project: [xuefeng-agent](https://github.com/ziqihe10-droid/xuefeng-agent)
- AI models: DeepSeek, Xiaomi MiMo, etc.
- Inspired by Zhang Xuefeng's college admission methodology

## License

[AGPL-3.0](LICENSE)
