# web-POS — Repository Audit

## Overview
- **Repo:** pyromartinc/web-POS
- **Size:** 19 MB
- **Created:** 2022-12-19
- **Description:** Point of Sale Application (Web and App)
- **API Endpoints:** 0 (consumer only)
- **Framework:** React Native (Expo)

## Findings

Web-based POS application. Nearly identical structure to tab-POS. Consumes pyromart Smart API.

### Structure
- Same component/hook pattern as mobile-POS
- CheckoutContext for checkout state management
- Product, category, and order hooks

## Verdict
No own API endpoints. POS client consuming Smart API.
