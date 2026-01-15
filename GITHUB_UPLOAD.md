# How to Upload to GitHub

Your repository is ready! Follow these steps to upload to GitHub:

## Step 1: Create a New Repository on GitHub

1. Go to [github.com](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name:** `youtube-downloader` (or your preferred name)
   - **Description:** "A simple Python script to download YouTube videos and audio"
   - **Visibility:** Public or Private (your choice)
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click **"Create repository"**

## Step 2: Connect Your Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Navigate to the youtube directory
cd youtube

# Add the remote repository (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Verify the remote was added
git remote -v

# Push your code to GitHub
git branch -M main
git push -u origin main
```

### Example:
If your GitHub username is `johndoe` and you named the repo `youtube-downloader`:

```bash
git remote add origin https://github.com/johndoe/youtube-downloader.git
git branch -M main
git push -u origin main
```

## Step 3: Verify Upload

1. Refresh your GitHub repository page
2. You should see all your files:
   - ✅ README.md
   - ✅ USER_GUIDE.md
   - ✅ youtube_downloader.py
   - ✅ requirements_youtube.txt
   - ✅ LICENSE
   - ✅ .gitignore

## Step 4: Add Repository Topics (Optional)

Make your repository more discoverable:

1. Go to your repository on GitHub
2. Click the ⚙️ gear icon next to "About"
3. Add topics:
   - `youtube`
   - `downloader`
   - `python`
   - `video-downloader`
   - `yt-dlp`
   - `youtube-dl`
   - `mp3`
   - `mp4`

## Step 5: Enable GitHub Pages (Optional)

To host your documentation:

1. Go to repository **Settings**
2. Scroll to **Pages** section
3. Under **Source**, select `main` branch
4. Click **Save**

## Quick Command Reference

```bash
# Check status
git status

# Add new files
git add .

# Commit changes
git commit -m "Your commit message"

# Push to GitHub
git push

# Pull latest changes
git pull

# View commit history
git log --oneline
```

## Troubleshooting

### Authentication Issues

If you get authentication errors, you may need to:

1. **Use Personal Access Token (PAT):**
   - Go to GitHub Settings → Developer settings → Personal access tokens
   - Generate new token with `repo` scope
   - Use token as password when pushing

2. **Use SSH instead of HTTPS:**
   ```bash
   git remote set-url origin git@github.com:YOUR_USERNAME/REPO_NAME.git
   ```

### Already Exists Error

If the remote already exists:
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

## Next Steps

After uploading:

1. ✅ Add a nice repository description
2. ✅ Add topics for discoverability
3. ✅ Star your own repository
4. ✅ Share with friends
5. ✅ Consider adding:
   - GitHub Actions for CI/CD
   - Issue templates
   - Contributing guidelines
   - Code of conduct

## Your Repository is Ready! 🎉

All files are committed and ready to push to GitHub.

**Current status:**
- ✅ Git initialized
- ✅ Files committed
- ✅ Ready to push

Just create the GitHub repository and run the commands above!
