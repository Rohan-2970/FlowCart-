# Mobile App UX Optimization Case Study

A ready-to-deploy full-stack product case study built with Next.js. The frontend renders an interactive UX optimization dashboard and the backend exposes structured case-study data through an API route.

## Features

- Product analysis view for mobile app navigation, discovery, and checkout workflows
- Interactive recommendations filtered by product area
- User journey friction map with severity indicators
- Success metric projections for conversion, session duration, and retention
- API route at `/api/case-study` that powers the frontend

## Tech Stack

- Next.js 15
- React 19
- TypeScript
- CSS modules through global app styles

## Run Locally

```bash
npm install
npm run dev
```

Open `http://localhost:3000`.

## Production Build

```bash
npm run build
npm start
```

## Deploy

This project is ready for Vercel:

```bash
npm install
npm run build
```

Then import the repository in Vercel. No environment variables are required.
