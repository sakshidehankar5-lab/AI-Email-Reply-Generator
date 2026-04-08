# 🚀 Setup Guide for Friends

## ⚠️ Important: Kya Share Karna Hai

### ✅ Share Karo (Safe Files):
```
ai-email-generator/
├── app.py
├── ai_service.py
├── database.py
├── requirements.txt
├── templates/
├── static/
├── .env.example
├── .gitignore
├── README.md
└── All .md files
```

### ❌ Share Mat Karo (Sensitive):
```
.env                    # Tumhari API key hai
email_replies.db        # Tumhara data hai
__pycache__/           # Python cache
venv/                  # Virtual environment
```

---

## 📦 Step-by-Step Setup (Dost Ke Liye)

### Step 1: Python Install Karo
- Download: https://www.python.org/downloads/
- Version: Python 3.8 ya usse upar
- Installation me "Add to PATH" check karo

### Step 2: Project Folder Extract Karo
```bash
# Folder me jao
cd ai-email-generator
```

### Step 3: Virtual Environment Banao
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Dependencies Install Karo
```bash
pip install -r requirements.txt
```

### Step 5: Groq API Key Lo (FREE)
1. Website: https://console.groq.com
2. Sign up karo (Google se bhi ho jayega)
3. API Keys section me jao
4. "Create API Key" click karo
5. Key copy karo

### Step 6: .env File Banao
```bash
# .env.example ko copy karo
copy .env.example .env    # Windows
cp .env.example .env      # Mac/Linux
```

### Step 7: .env File Edit Karo
File kholo aur API key paste karo:
```
GROQ_API_KEY=gsk_your_actual_key_here
SECRET_KEY=any-random-string-12345
```

### Step 8: Server Run Karo
```bash
python app.py
```

### Step 9: Browser Me Kholo
```
http://localhost:5000
```

---

## 🎯 Quick Commands

### Start Server:
```bash
cd ai-email-generator
venv\Scripts\activate    # Windows
python app.py
```

### Stop Server:
```
CTRL + C
```

### Deactivate Virtual Environment:
```bash
deactivate
```

---

## 🐛 Common Problems & Solutions

### Problem 1: "Python not found"
**Solution:** Python install karo aur PATH me add karo

### Problem 2: "pip not found"
**Solution:** 
```bash
python -m pip install --upgrade pip
```

### Problem 3: "Module not found"
**Solution:**
```bash
pip install -r requirements.txt
```

### Problem 4: "Port 5000 already in use"
**Solution:** app.py me port change karo:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Problem 5: "API key invalid"
**Solution:** 
- Groq console me jao
- New API key generate karo
- .env file me update karo
- Server restart karo

---

## 📱 Share Kaise Kare

### Option 1: ZIP File (Recommended)
1. Project folder ko ZIP karo
2. `.env` file delete kar do (security)
3. `venv/` folder delete kar do (size kam hoga)
4. ZIP share karo

### Option 2: GitHub (Best for Developers)
```bash
# .gitignore already hai, safe hai
git init
git add .
git commit -m "Initial commit"
git push
```

### Option 3: Google Drive / Dropbox
- Folder upload karo
- Link share karo
- `.env` file pehle delete karo

---

## 🔒 Security Tips

1. ❌ **Kabhi .env file share mat karo**
2. ❌ **API key screenshot mat lo**
3. ✅ **Har banda apni API key use kare**
4. ✅ **GitHub pe push karne se pehle .gitignore check karo**

---

## 💰 Cost

**100% FREE**
- Groq API: Free (14,400 requests/day)
- No credit card needed
- No hidden charges

---

## 📞 Help Needed?

Agar koi problem ho to:
1. README.md padho
2. TROUBLESHOOTING.md dekho
3. Terminal error screenshot lo
4. Google karo error message

---

## 🎁 Bonus: One-Line Setup (Advanced)

```bash
# Windows
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && python app.py

# Mac/Linux
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python app.py
```

---

**Happy Coding! 🚀**
