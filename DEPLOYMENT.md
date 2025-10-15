# Vercel Deployment Guide

## Prerequisites
- A Vercel account (sign up at https://vercel.com)
- Vercel CLI installed (optional, for command-line deployment)

## Deployment Methods

### Method 1: Deploy via Vercel Web Interface (Recommended)

1. **Push your code to GitHub:**
   ```bash
   git add .
   git commit -m "Add Vercel deployment configuration"
   git push origin main
   ```

2. **Import to Vercel:**
   - Go to https://vercel.com/new
   - Import your GitHub repository
   - Vercel will automatically detect the Flask application
   - Click "Deploy"

3. **Configuration:**
   - Vercel will use the `vercel.json` file for configuration
   - No additional settings needed

### Method 2: Deploy via Vercel CLI

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   cd e:\Harvard\Fall2025\CS1060\Homework\HW6\hw6_1
   vercel
   ```

4. **For production deployment:**
   ```bash
   vercel --prod
   ```

## Files Added for Vercel Deployment

- **`vercel.json`**: Configuration file that tells Vercel how to build and route your Flask application
- **`.vercelignore`**: Specifies files/folders to exclude from deployment
- **`app.py`**: Modified to export the app for serverless compatibility

## Environment Variables (if needed)

If your app requires environment variables:
1. Go to your project settings in Vercel dashboard
2. Navigate to "Settings" > "Environment Variables"
3. Add your variables (e.g., SECRET_KEY, API keys, etc.)

## Post-Deployment

After deployment, Vercel will provide:
- A production URL (e.g., `your-app.vercel.app`)
- Preview URLs for each deployment
- Automatic HTTPS

## Troubleshooting

- **Build fails:** Check the build logs in Vercel dashboard
- **Routes not working:** Verify `vercel.json` routes configuration
- **Static files missing:** Ensure templates and static folders are not in `.vercelignore`

## Notes

- Flask runs in serverless mode on Vercel
- Cold starts may occur on the free tier
- Database connections should use connection pooling for serverless
