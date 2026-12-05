# Instructor Hosting Guide (GitHub Pages, Codespaces & Optional Render.com)

Everything here requires **$0 cost** and **no credit card** for students or instructors—keeping setup painless for novice college students.

---

## 1. GitHub Pages Student Portal (Recommended — 2 Clicks!)
Your repository includes `.github/workflows/pages.yml` and `workshop-docs/index.html`, which publish the interactive slides, scoreboard, and novice quickstart at:
> **https://palaniramkumar.github.io/devops-workshop/**

### How to Enable Once
1. Open `https://github.com/palaniramkumar/devops-workshop/settings/pages`.
2. Under **Build and deployment → Source**, choose **GitHub Actions**.
3. Wait ~30 seconds (or trigger **Actions → Deploy Workshop Portal to GitHub Pages → Run workflow**) and open `https://palaniramkumar.github.io/devops-workshop/`.

---

## 2. GitHub Codespaces for Novice Students (Already Active!)
`.devcontainer/devcontainer.json` automatically provisions Python 3.12, `pytest`, `pytest-cov`, `ruff`, and auto-forwarded ports `8000` & `8001` whenever any student opens a Codespace on their fork!
- Every GitHub Free account includes **60 hours/month** free Codespaces usage—no local Python, Git, or virtualenv installation needed!
- Students on very weak laptops or restricted college lab PCs simply click **Fork → `<> Code` → Codespaces → Create codespace on main**.

---

## 3. Optional: Host the Live Coin Toss App on Render.com (For Phones & Live CD)
Want students to open **Toss the Coin** on their **phones** and watch **Continuous Deployment (CD)** redeploy automatically when a PR merges to `main`?

1. Sign in to [https://render.com](https://render.com) with GitHub (Free tier, no credit card required).
2. Click **New → Blueprint** (or **Web Service**) and select `palaniramkumar/devops-workshop`.
3. Render reads `render.yaml` automatically (`HOST=0.0.0.0 python3 -m coin_toss.web`, `healthCheckPath: /health`, `autoDeploy: true`).
4. Share your live `https://<service-name>.onrender.com` URL on Slide 1!
*(Note: Free Render instances sleep after 15 mins of inactivity and take ~30s to wake up—open the URL 1 minute before starting your demo.)*

---

## 4. Keep Jenkins Local (Do NOT Host in Cloud)
Keep **Jenkins** on your Mac (`http://127.0.0.1:8080`, `brew services start jenkins-lts`). Students only need to see Jenkins on your projector during Day 2 Activity 08.
