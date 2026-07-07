# AEPTFGV2 — API Endpoint Documentation

**Repository:** `pyromartinc/AEPTFGV2`  
**Framework:** Express.js + Vite + TypeScript  
**Deployment:** Vercel (serverless)  
**Last Updated:** 2026-02-07  

---

## Overview

AEPTFGV2 is an investor-founder matching platform. It provides APIs for managing founders, investors, matches, pitch deck analysis, and credits configuration.

## Authentication

No authentication mechanism implemented. All endpoints are publicly accessible.

## Base URL

```
https://<vercel-deployment>.vercel.app
```

## Endpoints

### Health & Utility

#### `GET /api/ping`
Returns a ping message.

**Response:**
```json
{
  "message": "ping"
}
```

---

#### `GET /api/health`
Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "timestamp": "2026-07-07T18:35:00.000Z"
}
```

---

#### `GET /api/demo`
Demo endpoint.

**Response:**
```json
{
  "message": "Hello from Express server"
}
```

---

### Founders

#### `GET /api/founders`
List all founders.

**Query Parameters:**
- `page` (optional) — Page number for pagination
- `limit` (optional) — Items per page

**Response:**
```json
{
  "founders": [...],
  "total": 100,
  "page": 1,
  "limit": 20
}
```

---

#### `POST /api/founders`
Create a new founder.

**Request Body:**
```json
{
  "name": "John Doe",
  "company": "Acme Inc",
  "email": "john@acme.com",
  ...
}
```

**Response:** `201 Created`
```json
{
  "founder": { ... }
}
```

---

#### `GET /api/founders/:id`
Get a specific founder by ID.

**Path Parameters:**
- `id` — Founder ID

**Response:**
```json
{
  "founder": { ... }
}
```

---

#### `PUT /api/founders/:founderId`
Update a founder.

**Path Parameters:**
- `founderId` — Founder ID

**Request Body:** Founder fields to update

**Response:**
```json
{
  "founder": { ... }
}
```

---

#### `GET /api/founders/:id/matches`
Get investor matches for a specific founder.

**Path Parameters:**
- `id` — Founder ID

**Response:**
```json
{
  "matches": [...]
}
```

---

#### `POST /api/founder/auth`
Authenticate a founder.

**Request Body:**
```json
{
  "email": "john@acme.com",
  "password": "..."
}
```

**Response:**
```json
{
  "token": "...",
  "founder": { ... }
}
```

---

#### `PUT /api/founders/:founderId/ask`
Update founder's ask amount.

**Path Parameters:**
- `founderId` — Founder ID

**Request Body:**
```json
{
  "askAmount": 500000
}
```

---

### Investors

#### `GET /api/investors`
Get investors from cluster.

**Query Parameters:**
- `cluster` (optional) — Cluster ID

---

#### `GET /api/investors/:id/matches`
Get matches for a specific investor.

**Path Parameters:**
- `id` — Investor ID

---

#### `GET /api/investors-database`
List all investors in the database.

**Query Parameters:**
- `page` (optional) — Page number
- `limit` (optional) — Items per page

---

#### `POST /api/investors-database`
Add a new investor to the database.

**Request Body:** Investor data

---

#### `GET /api/investors-database/:investorId`
Get a specific investor by ID.

**Path Parameters:**
- `investorId` — Investor ID

---

#### `PUT /api/investors-database/:investorId`
Update an investor.

**Path Parameters:**
- `investorId` — Investor ID

**Request Body:** Investor fields to update

---

#### `PUT /api/investors-database/:investorId/temperature`
Update investor temperature (warmth score).

**Request Body:**
```json
{
  "temperature": "warm"
}
```

---

### Matches

#### `PUT /api/matches/:matchId/rating`
Rate a specific match.

**Path Parameters:**
- `matchId` — Match ID

**Request Body:**
```json
{
  "rating": 5
}
```

---

### Analytics

#### `GET /api/stats`
Get platform statistics.

**Response:**
```json
{
  "foundersCount": 100,
  "investorsCount": 50,
  "matchesCount": 200
}
```

---

### Media & AI

#### `GET /api/youtube-videos`
List YouTube videos.

---

#### `GET /api/deck-analysis/:gdriveFileId`
Get pitch deck analysis from Google Drive.

**Path Parameters:**
- `gdriveFileId` — Google Drive file ID

---

#### `POST /api/ai/deck/analyze`
Analyze a pitch deck using AI.

**Content-Type:** `multipart/form-data`

**Form Data:**
- `file` — Pitch deck file (PDF, PPT, etc.)

**Response:**
```json
{
  "analysis": "...",
  "score": 85,
  "recommendations": [...]
}
```

---

### Credits Configuration

#### `GET /api/credits-config`
Get credits configuration.

---

#### `PUT /api/credits-config`
Update credits configuration.

**Request Body:** Credits configuration object

---

#### `PUT /api/credits-config/:activity`
Update credit configuration for a specific activity.

**Path Parameters:**
- `activity` — Activity name

---

## Route Handler Files

| Route File | Handler |
|-----------|---------|
| `server/routes/add-founder.ts` | addFounder |
| `server/routes/add-investor.ts` | addInvestor |
| `server/routes/ai-deck-analyze.ts` | analyzePitchDeck, multerUpload |
| `server/routes/credits-config.ts` | getCreditsConfig, updateCreditsConfig, updateActivityCredit |
| `server/routes/deck-analysis.ts` | getDeckAnalysis |
| `server/routes/demo.ts` | handleDemo |
| `server/routes/founder-ask.ts` | updateFounderAsk |
| `server/routes/founder-auth.ts` | authenticateFounder |
| `server/routes/founders.ts` | getFounders, getFounderById, getFounderMatches, getStats |
| `server/routes/get-investor.ts` | getInvestorById |
| `server/routes/health.ts` | healthCheck |
| `server/routes/interactions.ts` | getInteractions, getStats |
| `server/routes/investor-temperature.ts` | updateInvestorTemperature |
| `server/routes/investors-cluster.ts` | getInvestorsFromCluster, getInvestorMatches |
| `server/routes/investors-database.ts` | getInvestorsDatabase |
| `server/routes/match-rating.ts` | updateMatchRating |
| `server/routes/update-founder.ts` | updateFounder |
| `server/routes/update-investor.ts` | updateInvestor |
| `server/routes/youtube-videos.ts` | getYouTubeVideos |

---

## Environment Variables

- `PING_MESSAGE` — Custom ping message
- Database connection (Supabase/Prisma)
- AI service keys (for deck analysis)
- YouTube API key