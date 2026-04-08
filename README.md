# 🚀 AI Email Reply Generator

A powerful Flask web application that generates professional email replies using AI in multiple languages.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![AI](https://img.shields.io/badge/AI-Groq-purple.svg)

## ✨ Features

- 🌍 **Multi-Language Support**: English, Hindi (हिंदी), Marathi (मराठी)
- 📧 **Bulk Generation**: Generate 10, 25, 50, or 100 email replies at once
- 🎨 **Multiple Tones**: Professional, Friendly, Formal, Apologetic
- 📏 **Flexible Length**: Short, Medium, Long replies
- 🌙 **Dark Mode**: Eye-friendly dark theme
- 📋 **One-Click Copy**: Copy any reply to clipboard instantly
- 💾 **History Tracking**: View all previously generated replies
- 🆓 **100% FREE**: Powered by Groq's free API
- ⚡ **Super Fast**: Lightning-fast AI responses
- 📱 **Responsive Design**: Works on all devices

## 🎯 Demo

Generate professional email replies in seconds:
1. Paste the email you received
2. Select language, tone, length, and number of replies
3. Click "Generate Replies"
4. Get 50+ AI-generated professional replies instantly!

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite
- **AI**: Groq API (Llama 3.3 70B)
- **Styling**: Custom CSS with dark mode

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/ai-email-generator.git
cd ai-email-generator
```

2. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Get FREE Groq API Key**
- Visit: https://console.groq.com
- Sign up (free, no credit card needed)
- Create API key

5. **Configure environment**
```bash
# Copy example env file
copy .env.example .env    # Windows
cp .env.example .env      # Mac/Linux

# Edit .env and add your API key
GROQ_API_KEY=your_api_key_here
SECRET_KEY=your_secret_key_here
```

6. **Run the application**
```bash
python app.py
```

7. **Open in browser**
```
http://localhost:5000
```

## 🎨 Screenshots

### Main Interface
- Clean, modern UI with gradient background
- Multi-language support
- Bulk reply generation

### Dark Mode
- Eye-friendly dark theme
- Smooth transitions
- Persistent preference

### Reply Cards
- Gmail-style card design
- Individual copy buttons
- Smooth animations

## 📖 Usage

### Basic Usage
1. Paste the email you want to reply to
2. Select your preferred language
3. Choose tone (Professional/Friendly/Formal/Apologetic)
4. Select length (Short/Medium/Long)
5. Choose number of replies (10/25/50/100)
6. Click "Generate Replies"
7. Copy your favorite reply!

### Advanced Features
- **History**: View all previously generated replies at `/history`
- **Dark Mode**: Toggle with 🌙 button (saves preference)
- **Keyboard Shortcut**: Ctrl+Enter to generate

## 🌍 Supported Languages

- **English**: Professional business English
- **हिंदी (Hindi)**: Native Hindi replies
- **मराठी (Marathi)**: Native Marathi replies

## 🔒 Security

- Environment variables for sensitive data
- .gitignore configured properly
- XSS prevention with HTML escaping
- Secure API calls

## 📊 API Limits

**Groq Free Tier:**
- 14,400 requests per day
- 30 requests per minute
- No credit card required
- No expiry

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Groq](https://groq.com) for providing free AI API
- [Flask](https://flask.palletsprojects.com/) for the web framework
- [Llama 3.3](https://ai.meta.com/llama/) for the AI model

## 📞 Support

If you have any questions or issues:
- Check the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide
- Read the [SETUP_FOR_FRIENDS.md](SETUP_FOR_FRIENDS.md) for detailed setup
- Open an issue on GitHub

## 🚀 Future Enhancements

- [ ] More languages (Spanish, French, German, etc.)
- [ ] Email templates library
- [ ] PDF export functionality
- [ ] Browser extension
- [ ] Email signature integration
- [ ] Custom tone creation
- [ ] Reply rating system

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

**Made with ❤️ using Flask and AI**
