# Upload to GitHub - Step by Step Guide

## Option 1: Using GitHub Desktop (Easiest)

1. **Download GitHub Desktop:**
   - Go to https://desktop.github.com/
   - Download and install

2. **Create Repository:**
   - Open GitHub Desktop
   - Click "File" → "New Repository"
   - Name: `FakeNewsDetection`
   - Local Path: `C:\FakeNewsDetection`
   - Click "Create Repository"

3. **Publish to GitHub:**
   - Click "Publish repository"
   - Add description: "Fake News Detection using Machine Learning - 97.6% accuracy"
   - Uncheck "Keep this code private" if you want it public
   - Click "Publish repository"

4. **Your GitHub link will be:**
   ```
   https://github.com/YOUR_USERNAME/FakeNewsDetection
   ```

---

## Option 2: Using Git Command Line

### Step 1: Initialize Git Repository
```bash
cd C:\FakeNewsDetection
git init
git add .
git commit -m "Initial commit: Fake News Detection ML Project with 97.6% accuracy"
```

### Step 2: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `FakeNewsDetection`
3. Description: `Fake News Detection using Machine Learning - 97.6% accuracy`
4. Choose Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

### Step 3: Push to GitHub
```bash
git remote add origin https://github.com/YOUR_USERNAME/FakeNewsDetection.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

---

## Option 3: Upload via Web Interface

1. **Create New Repository:**
   - Go to https://github.com/new
   - Name: `FakeNewsDetection`
   - Description: `Fake News Detection using Machine Learning - 97.6% accuracy`
   - Click "Create repository"

2. **Upload Files:**
   - Click "uploading an existing file"
   - Drag and drop these files:
     - app.py
     - train_model.py
     - predict.py
     - preprocessing.py
     - deep_learning_model.py
     - requirements.txt
     - README.md
     - HOW_TO_RUN.md
     - .gitignore
   - Click "Commit changes"

---

## Files to Upload

### Essential Files (MUST include):
- ✅ `app.py`
- ✅ `train_model.py`
- ✅ `predict.py`
- ✅ `preprocessing.py`
- ✅ `deep_learning_model.py`
- ✅ `requirements.txt`
- ✅ `README.md`
- ✅ `HOW_TO_RUN.md`
- ✅ `.gitignore`

### DO NOT Upload (Too Large / Generated):
- ❌ `.venv/` (virtual environment)
- ❌ `__pycache__/` (Python cache)
- ❌ `*.pkl` files (model files - can be regenerated)
- ❌ `*.csv` files (datasets - too large)
- ❌ Test/verification scripts

---

## After Uploading

Your repository will be accessible at:
```
https://github.com/YOUR_USERNAME/FakeNewsDetection
```

Share this link with anyone who wants to use your project!

---

## Updating Your Repository Later

```bash
git add .
git commit -m "Update: description of changes"
git push
```

---

## Making Your README Look Professional

The README.md file is already formatted with:
- ✅ Badges and emojis
- ✅ Project overview
- ✅ Installation instructions
- ✅ Usage examples
- ✅ Performance metrics
- ✅ Technical details

Your GitHub repository will look professional and complete!
