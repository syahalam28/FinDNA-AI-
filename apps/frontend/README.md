# 🎨 FinDNA AI — Next.js 14 Web Platform

The frontend application for **FinDNA AI** is built on **Next.js 14** (App Router), **TypeScript**, **Tailwind CSS**, **Framer Motion**, and **Recharts**. It delivers a dual-portal interface for retail banking clients and Relationship Managers (RMs).

---

## 🌟 Key Features

1. **Gamified Behavioral Arena (`/assessment`):**
   - **Mission 1: Treasure Choice:** Loss vs Gain framing with prospect theory telemetry.
   - **Mission 2: Market Crash:** Live animated -38% volatility drawdown simulator with panic metrics.
   - **Mission 3: Delayed Reward:** Compounding patience curve with hyperbolic discounting.
   - **Mission 4: Lifestyle Simulator:** 50/30/20 interactive budget sliders and liquidity shock survival.
2. **Financial DNA Radar & Portal (`/dna/[sessionId]`):**
   - 6-axis Recharts radar visualizer with national benchmark overlay.
   - Archetype showcase card with psychometric strengths & blindspots.
   - Personalized CIMB Wealth Product shelf.
   - Real-time conversational AI Coach drawer with Server-Sent Events (SSE) streaming.
3. **Relationship Manager Intelligence Dashboard (`/rm-dashboard`):**
   - Client portfolio roster with behavioral drift alert filtering.
   - 1-click AI Meeting Briefing Pack generator for RM client reviews.

---

## ⚙️ Configuration & Environment Variables

Copy the example environment configuration:
```bash
cp .env.example .env.local
```

| Variable | Default | Description |
|---|---|---|
| `NEXT_PUBLIC_API_URL` | `http://127.0.0.1:8000` | Backend API base address |

---

## 🚀 Running the Frontend

### Development Mode
```bash
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) in your browser.

### Production Build & Run
```bash
npm run build
npm run start
```

---

## 🧪 Quality & Type Verification

```bash
npm run typecheck    # tsc --noEmit
npm run lint         # next lint
```
