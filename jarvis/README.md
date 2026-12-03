# JARVIS Document Workspace

JARVIS is a React app for asking questions about your PDFs and text files.
Drop files into the document panel, then ask a question or choose a suggested
prompt. The app asks Gemini to cite the file and PDF page where available.

PDF, TXT, and Markdown files are supported. A workspace accepts up to eight files
at 20 MB each, with a combined limit of 240,000 text characters. Image-only PDFs
need OCR before upload.

## Run locally

Use Node.js 24 and npm. Copy `.env.example` to `.env`, then set
`GOOGLE_API_KEY` in that local file. `GEMINI_MODEL` is optional.

```sh
npm ci
npm run dev
```

Open the local URL printed by Vite. Use `npm run build` to build the production
frontend.

## Publish the repository to GitHub

Extract the source ZIP and open its root directory, where `package.json` and
`netlify.toml` are located. Create an empty GitHub repository. Run the following
from the extracted directory and replace the example URL with your repository URL.

```sh
git init -b main
git add .
git commit -m "Add JARVIS Document Workspace"
git remote add origin https://github.com/YOUR-USERNAME/jarvis.git
git push -u origin main
```

[GitHub guide for publishing an existing project](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)

## Connect the GitHub repository to Netlify

1. In Netlify, choose **Add new project**, then **Import an existing project**.
2. Choose **GitHub**, authorize the Netlify GitHub App for the repository, and
   select the JARVIS repository. Use the `main` branch and leave the base directory
   blank. Netlify reads the build command, publish directory, and functions
   directory from `netlify.toml`.
3. Set `GOOGLE_API_KEY` in the project's Netlify environment variables. If the
   team plan offers variable scopes, use **Functions**. Use `GEMINI_MODEL` to
   override the default model if needed. Leave this public setting unmarked as a secret.
4. Deploy the project. If you set the key after the first deployment, redeploy.
   Open the Netlify URL and verify by uploading a TXT file and asking a question.
   Future pushes to `main` trigger production deployments.

[Netlify guide for importing an existing repository](https://docs.netlify.com/manage/projects/add-new-project/)

## How it handles files

The browser extracts text and keeps files and chat in tab memory. When you ask a
question, the app sends the extracted text and question to a Netlify Function,
which calls Gemini with the server-side key. A publicly hosted site exposes the
question endpoint and uses the Gemini quota associated with that key.
