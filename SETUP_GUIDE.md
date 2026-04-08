# 🚀 OpenAI API Key Setup Guide

## Step 1️⃣: OpenAI API Key Generate Karo

1. Browser me jao: **https://platform.openai.com/api-keys**
2. Login karo (ya Sign up karo agar account nahi hai)
3. **"Create new secret key"** par click karo
4. Key ka naam do (optional) aur **Create** karo
5. Aapko key milegi aisi:
   ```
   sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```
6. ⚠️ **IMPORTANT:** Is key ko copy kar lo aur safe rakho! Ye sirf ek baar dikhegi.

## Step 2️⃣: .env File Me API Key Dalo

1. Project folder me `.env` file already bani hui hai
2. File open karo aur ye line edit karo:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
3. `your_openai_api_key_here` ko replace karo apni actual key se:
   ```
   OPENAI_API_KEY=sk-proj-abc123xyz456...
   ```
4. File save karo

## Step 3️⃣: Flask Server Restart Karo

Terminal me:
1. **CTRL + C** dabao (server band karne ke liye)
2. Phir dobara run karo:
   ```bash
   python app.py
   ```

## Step 4️⃣: Browser Me Test Karo

1. Browser me jao: **http://localhost:5000**
2. Koi email paste karo
3. Tone aur Length select karo
4. **"Generate Reply"** button click karo
5. AI reply generate ho jayega! ✨

## 💰 OpenAI Pricing (Important!)

- GPT-3.5-turbo: ~$0.002 per 1000 tokens (bahut sasta)
- Ek email reply: ~$0.001 (1 paisa se bhi kam)
- Free trial: $5 credit milta hai new accounts ko

## ⚠️ Troubleshooting

### Error: "Invalid API Key"
- Check karo key sahi copy hui hai
- Spaces ya extra characters nahi hone chahiye
- Key `sk-` se start honi chahiye

### Error: "Rate limit exceeded"
- Free tier limit cross ho gaya
- Thoda wait karo ya billing setup karo

### Error: "Insufficient quota"
- Free credits khatam ho gaye
- OpenAI dashboard me billing add karo

## 🔒 Security Tips

- ❌ `.env` file ko GitHub par upload mat karo
- ✅ `.gitignore` me `.env` already add hai
- ✅ API key ko kabhi code me directly mat likho
- ✅ Key ko secret rakho

## 📞 Need Help?

Agar koi problem ho toh:
1. Terminal me error message check karo
2. `.env` file me key verify karo
3. OpenAI dashboard me usage check karo

---

**Happy Coding! 🎉**
