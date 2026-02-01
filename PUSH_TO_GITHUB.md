# Push Code to Your GitHub Repository
# Repository: https://github.com/kumar90kishore/fake-news

## Step 1: Install Git (if not already installed)

Download and install Git from: https://git-scm.com/download/win
- During installation, keep all default settings
- Restart PowerShell after installation

## Step 2: Configure Git (First time only)

Open PowerShell in C:\FakeNewsDetection and run:

```bash
git config --global user.name "kumar90kishore"
git config --global user.email "your_email@example.com"
```

## Step 3: Initialize and Push Code

```bash
# Navigate to project folder
cd C:\FakeNewsDetection

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Add Fake News Detection ML Project - 97.6% accuracy with 102K training data"

# Add your GitHub repository as remote
git remote add origin https://github.com/kumar90kishore/fake-news.git

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

If you get authentication error, you'll need to use a Personal Access Token:
1. Go to: https://github.com/settings/tokens
2. Generate new token (classic)
3. Select scopes: repo, workflow
4. Copy the token
5. Use it as password when pushing

## Alternative: Using GitHub Desktop (Easier!)

1. **Download GitHub Desktop**: https://desktop.github.com/

2. **Open GitHub Desktop**
   - File → Add Local Repository
   - Choose: C:\FakeNewsDetection
   - Click "create a repository" if prompted

3. **Publish Repository**
   - Click "Publish repository"
   - Repository name: fake-news
   - Uncheck "Keep this code private"
   - Click "Publish repository"

Your code will be at: https://github.com/kumar90kishore/fake-news

## What Will Be Uploaded:

✅ Core Files:
- app.py (Streamlit web interface)
- train_model.py (Model training)
- predict.py (Prediction module)
- preprocessing.py (Text preprocessing)
- deep_learning_model.py (LSTM model)
- requirements.txt (Dependencies)
- README.md (Documentation)
- HOW_TO_RUN.md (Instructions)
- .gitignore (Git ignore file)

❌ Excluded (automatic via .gitignore):
- .venv/ (Virtual environment - too large)
- *.pkl files (Model files - can be regenerated)
- *.csv files (Datasets - too large)
- __pycache__/ (Python cache)

## After Pushing

Your repository will be live at:
https://github.com/kumar90kishore/fake-news

Others can clone it with:
```bash
git clone https://github.com/kumar90kishore/fake-news.git
cd fake-news
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

## Updating Later

When you make changes:
```bash
git add .
git commit -m "Description of changes"
git push
```
