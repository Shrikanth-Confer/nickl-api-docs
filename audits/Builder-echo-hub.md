# Builder-echo-hub — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/Builder-echo-hub
- **Stack:** Netlify Functions (TypeScript) + Vite/React frontend
- **Auth:** None (function is a no-op placeholder)
- **Scanned:** 2026-07-07

## Endpoints

### [POST] /.netlify/functions/hubspot-contact
- **Purpose:** Originally intended to handle HubSpot contact form submissions server-side. **Currently a stub/placeholder** — returns a static 200 response indicating EmailJS handles form submissions client-side.
- **Auth:** None
- **Params:** None (ignores incoming event body)
- **Response:**
  ```json
  {
    "message": "EmailJS is handling form submissions client-side"
  }
  ```
  - Status: 200
  - Content-Type: application/json
- **Notes:** The function body explicitly comments: "This function is no longer needed - EmailJS handles everything client-side. Keeping this as a placeholder in case you need it later."

## Notes

- **No active server-side API endpoints.** The single Netlify function is a disabled placeholder.
- **Form submissions are handled entirely client-side** via EmailJS (a third-party service that sends emails directly from the browser).
- **Frontend** is a Vite + React + TypeScript app with Tailwind CSS, shadcn/ui components, and an AP (Accounts Payable) dashboard module (`useAPDashboard` hook).
- The AP dashboard component (`src/components/ap-module/hooks/useAPDashboard.ts`) contains extensive business logic for bill management, duplicate detection, aging analysis, La-Z-boy weekly exports, and payment posting — but all data is passed in via props (`APDashboardProps`), meaning the data source is external/injected, not fetched from an API within this repo.
- **No backend API for AP data** — the dashboard receives data through callback props (`onMarkReceived`, `onPostPayment`, `onDeleteBill`, `onDismissDuplicate`, `onGetLzbExportUrl`, `onGetAgingExportUrl`), suggesting the parent application or an external service provides the data.