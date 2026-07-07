# AEP-TFG — API Endpoint Documentation

**Repository:** `pyromartinc/AEP-TFG`  
**Framework:** Express.js + Vite + Prisma  
**Deployment:** Vercel (serverless)  
**Last Updated:** 2026-08-12  

---

## Overview

AEP-TFG is the earlier version of the investor-founder matching platform (superseded by AEPTFGV2). It provides progression tracking, database CRUD operations, and BEN rating checks.

## Authentication

No authentication mechanism implemented.

## Base URL

```
https://<vercel-deployment>.vercel.app
```

## Endpoints

### Health & Utility

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/ping` | Health check with timestamp |
| GET | `/ping` | Health check with timestamp |
| GET | `/api/demo` | Demo endpoint |
| GET | `/test/db` | Test database connection |
| GET | `/simple-test` | Simple test endpoint |

### Progression Tracking

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/progression` | List all company progression records |
| GET | `/api/progression/:companyId` | Get progression for a specific company |
| POST | `/api/progression/:companyId` | Initialize progression tracking for a company |
| PUT | `/api/progression/:companyId` | Update multiple progression steps |
| PUT | `/api/progression/:companyId/:step` | Update a single progression step |

### Investors (via databaseRouter)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/investors` | List all investors |
| GET | `/investors/:id` | Get investor by ID |
| POST | `/investors` | Create a new investor |
| GET | `/investor-matches/:investorId` | Get matches for an investor |
| GET | `/debug/investor/:name` | Debug: lookup investor by name |
| GET | `/debug/company/:name` | Debug: lookup company by name |
| GET | `/debug/match/:investorId/:founderId` | Debug: lookup specific match |

### Founders & Interactions

| Method | Path | Description |
|--------|------|-------------|
| GET | `/founders` | List all founders |
| GET | `/interactions` | List all interactions |
| GET | `/test/connection` | Test database connection |

### Rating Check

| Method | Path | Description |
|--------|------|-------------|
| GET | `/check-ben-rating/:investorName/:companyName` | Check BEN rating for investor-company pair |

## Route Files

| File | Description |
|------|-------------|
| `server/routes/progression.ts` | Company progression CRUD |
| `server/routes/database.ts` | Investor/founder/interaction CRUD |
| `server/routes/check-rating.ts` | BEN rating checker |
| `server/routes/test.ts` | DB test routes |
| `server/routes/simple-test.ts` | Simple test |
| `server/routes/demo.ts` | Demo handler |

## Database

Uses Prisma ORM (`server/lib/prisma.ts`). Schema defined in Prisma configuration.

## Catch-All

Unmatched routes return 404 with available route list:
```json
{
  "error": "Route not found",
  "path": "/unknown",
  "method": "GET",
  "availableRoutes": ["/ping", "/api/ping", "/investors", "/founders", "/api/investors", "/api/founders"]
}
```