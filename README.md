<h1 align="center">🎬 Emoji Story Teller</h1>

<p align="center">
  <b>Turn boring text into cinematic drama + emoji magic ✨</b><br>
  Built with <b>Streamlit + LangChain + Groq LLM</b>
</p>

<p align="center">
  ⚡ AI-powered storytelling engine that transforms your input into movie-style narration + emoji sequence
</p>

---

## 🌟 Demo Idea

<p>
Type something like:
</p>

<blockquote>
I missed my alarm and my phone is dead
</blockquote>

<p>
And boom 💥 you get:
</p>

- 🎬 A dramatic Hollywood-style script  
- 😄 A pure emoji-based emotional translation  

---

## ✨ Features

<ul>
  <li>🧠 AI-powered cinematic story generation</li>
  <li>🎭 Emoji-based emotional translation</li>
  <li>⚡ Fast inference using Groq (LLaMA 3.1 8B)</li>
  <li>🔀 Parallel AI chains using <b>RunnableParallel</b></li>
  <li>🎨 Beautiful Streamlit UI with custom CSS styling</li>
  <li>🔥 Real-time generation with loading spinner</li>
</ul>

---

## 🧱 Tech Stack

<ul>
  <li>🐍 Python</li>
  <li>🌐 Streamlit</li>
  <li>🔗 LangChain</li>
  <li>⚡ Groq API (LLaMA 3.1 8B Instant)</li>
  <li>🧪 python-dotenv</li>
</ul>

---

## 🧠 Architecture Flow

<pre>
User Input
   │
   ▼
Prompt 1 → Movie-style dramatic description
   │
   ├── RunnableParallel
   │
   ▼
Prompt 2 → Emoji transformation (based on description)
   │
   ▼
Groq LLM (LLaMA 3.1 8B)
   │
   ▼
Streamlit UI renders:
🎬 Script + 😄 Emojis
</pre>

---

## ⚙️ Installation

<h3>1. Clone the repo</h3>

<pre>
git clone https://github.com/smilingstar78/emoji-story-teller.git
cd emoji-story-teller
</pre>

---

<h3>2. Install dependencies</h3>

<pre>
pip install -r requirements.txt
</pre>

---

<h3>3. Setup environment variables</h3>

<p>Create a <code>.env</code> file:</p>

<pre>
GROQ_API_KEY=your_api_key_here
</pre>

---

## 🚀 Run the App

<pre>
streamlit run app.py
</pre>

<p>
Then open:
<br>
<b>http://localhost:8501</b>
</p>

---

## 🎬 Example Output

<h3>Input:</h3>

<blockquote>
I woke up late and missed my interview
</blockquote>

<h3>Output:</h3>

<div style="background:#fff3f3;padding:10px;border-left:4px solid #ff4b4b;">
<b>🎬 Hollywood Script:</b><br>
"The morning shattered into chaos as destiny knocked too early and was ignored..."
</div>

<br>

<div style="background:#eafff3;padding:10px;border-left:4px solid #00c864;">
<b>😄 Emoji Version:</b><br>
⏰😴🚫💼😱🏃‍♂️💔
</div>

---

## 🔀 Key Concept Used

<h3>RunnableParallel (LangChain)</h3>

<p>
This project uses <b>parallel AI execution</b>:
</p>

<ul>
  <li>One chain generates dramatic storytelling</li>
  <li>Another chain converts it into emojis</li>
</ul>

---

## 💡 Future Upgrades

<ul>
  <li>🎙️ Voice narration (Text-to-Speech)</li>
  <li>🎥 AI-generated background videos</li>
  <li>🌍 Multi-language storytelling</li>
  <li>🎭 Style selector (horror, romance, comedy)</li>
  <li>📱 Mobile-optimized UI</li>
</ul>

---

## 👨‍💻 Author

<p>
Built with curiosity ⚡ creativity 🎨 and AI experimentation 🧠<br>
Perfect for <b>portfolio + GenAI showcase</b>
</p>

---

## ⭐ Support

<p>
If you like this project:
</p>

<ul>
  <li>⭐ Star the repo</li>
  <li>🚀 Fork and improve it</li>
  <li>🧠 Build your own AI twist</li>
</ul>

---

## 📬 Contact Me

Connect with me through any of the platforms below:

<p align="center">
  <a href="https://www.linkedin.com/in/muskan-tariq-095a50282/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
  <a href="https://www.instagram.com/ai_enthusiast86?igsh=dnRyenAwdTBxdTZ6" target="_blank">
    <img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white" />
  </a>
  <a href="mailto:muskantariq2003@gmail.com" target="_blank">
    <img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" />
  </a>
  <a href="https://www.youtube.com/@ai_enthusiast86?si=bYV1AgkBoCMVUBiK" target="_blank">
    <img src="https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white" />
  </a>
</p>

----

<p align="center">
  <b>Made with ❤️ + LangChain + Chaos Energy</b>
</p>
