# 🚀 Deploying InstaCity to Render.com (AI-Native)

We have switched to **Gemini Search Grounding** for fetching Instagram data. This is much easier to deploy because it runs entirely in the browser and doesn't require a Python backend or scraping proxies.

---

## 🛠️ How to Deploy (The Simple Way)

Since the app is now a standard React + Express app, you can deploy it as a **Web Service** on Render.

1.  **Go to Render Dashboard**: [dashboard.render.com](https://dashboard.render.com)
2.  **Click "New +"** -> **"Web Service"**.
3.  **Connect your GitHub Repository**.
4.  **Settings**:
    *   **Runtime**: `Node`
    *   **Build Command**: `npm install && npm run build`
    *   **Start Command**: `npm start`
5.  **Environment Variables**:
    *   Add `GEMINI_API_KEY`: Your Google Gemini API Key.
    *   Add `NODE_ENV`: `production`
6.  **Click "Deploy Web Service"**.

---

## ✨ Why this is better:
*   **No Blocking**: We use Google Search to find Instagram stats, so Instagram won't block your server.
*   **No Python Needed**: The entire app runs on Node.js.
*   **Real-Time**: Gemini uses Google Search to find the most recent public stats for any user.
*   **One Service**: You only need one Web Service on Render.

---

## 📂 What I've Updated:
1.  **`src/services/geminiService.ts`**: The new service that uses Gemini Search Grounding.
2.  **`src/components/LoadingScreen.tsx`**: A new "Git City" style terminal loading screen.
3.  **`App.tsx`**: Updated to use the new search logic and loading experience.
4.  **`server.ts`**: Simplified to a standard static file server.
