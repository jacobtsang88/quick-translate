# quick-translate
Watch anime. CC doesn't translate stuff on screen. Want to see what it is in English. Use OpenCV to make this tool. Good

## Requirements
- macOS Sequoia 15+
- Python 3.9+
- [Homebrew](https://brew.sh)

## How to run
### 1. Install Tesseract
```bash
brew install tesseract tesseract-lang
```

### 2. Install Python dependencies
```bash
pip3 install -r requirements.txt
```

### 3. Grant permissions
Go to **System Settings → Privacy & Security**:
- **Accessibility** → add terminal
- **Screen Recording** → add terminal

## Usage

```bash
python3 main.py
```

Then press **Cmd + Shift + O** on any screen with text.
Works best when you are full screen with no additional text (like when watching anime).