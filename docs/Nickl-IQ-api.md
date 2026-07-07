# Nickl.IQ — API Endpoint Documentation

**Repository:** `pyromartinc/Nickl.IQ`  
**Framework:** Express.js + Vite + TypeScript  
**Deployment:** Vercel (serverless) + standalone Node.js  
**Last Updated:** 2026-04-06  

---

## Overview

Nickl.IQ is a SKU analytics and subscription management platform built with Express.js. It provides product tracking, Stripe-based subscription management with 6-month free trials, and payment method handling.

## Authentication

No API-level authentication implemented. Stripe handles customer authentication via payment methods.

## Base URL

```
https://<vercel-deployment>.vercel.app  (Vercel)
http://localhost:3000  (standalone)
```

## Endpoints

### Health & Utility

#### `GET /api/ping`
Health check.

**Response:**
```json
{ "message": "ping" }
```

#### `GET /api/demo`
Demo endpoint.

**Response:**
```json
{ "message": "Hello from Express server" }
```

---

### Products

#### `GET /api/products`
Retrieves products from MariaDB. Attempts to query a `products` table. If the table doesn't exist, falls back to a database connectivity check.

**Response (with products table):**
```json
{
  "ok": true,
  "source": "db",
  "count": 10,
  "products": [
    { "id": 1, "name": "...", "category": "...", "brand": "..." }
  ]
}
```

**Response (table not found, DB connected):**
```json
{
  "ok": true,
  "source": "db",
  "message": "Connected to MariaDB. Create a `products` table to return products.",
  "ping": { ... }
}
```

#### `GET /products`
Same handler as `/api/products` (Vercel API route).

---

### Subscription Management

#### `POST /api/create-subscription`
Creates a Stripe subscription with a 6-month free trial for SKU tracking.

**Request Body:**
```json
{
  "paymentMethodId": "pm_xxx",
  "skuCount": 25,
  "customerInfo": {
    "email": "customer@example.com",
    "fullName": "John Doe",
    "companyName": "Acme Inc",
    "phoneNumber": "+1234567890",
    "location": "NYC",
    "ipAddress": "1.2.3.4"
  }
}
```

**Response (success):**
```json
{
  "subscription": { ... },
  "success": true,
  "message": "Subscription created successfully!"
}
```

**Response (requires action):**
```json
{
  "subscription": { ... },
  "clientSecret": "pi_xxx_secret_xxx",
  "requiresAction": true
}
```

**Pricing:** $20.00/SKU/year, 6-month free trial.

---

#### `GET /api/get-subscription`
Retrieves subscription details for a customer by email.

**Query Parameters:**
- `customerEmail` (required) — Customer's email address

**Response:**
```json
{
  "hasSubscription": true,
  "subscription": {
    "id": "sub_xxx",
    "plan": "SKU Tracking Service",
    "status": "active",
    "currentPeriodEnd": "2027-01-07",
    "nextBillingDate": "2027-01-07",
    "skuCount": 25,
    "pricePerSKU": 20.00,
    "totalAmount": 500.00,
    "billingPeriod": "year",
    "createdAt": "2026-07-07T18:35:00.000Z",
    "isInTrial": true,
    "trialEnd": "2027-01-07",
    "trialDaysRemaining": 183
  },
  "customer": {
    "id": "cus_xxx",
    "email": "customer@example.com",
    "name": "John Doe",
    "phone": "+1234567890",
    "description": "Acme Inc - SKU Analytics Customer",
    "metadata": { ... }
  },
  "paymentMethods": [
    {
      "id": "pm_xxx",
      "type": "card",
      "brand": "visa",
      "last4": "4242",
      "expiryMonth": 12,
      "expiryYear": 2030,
      "isDefault": true
    }
  ],
  "billingHistory": [
    {
      "id": "in_xxx",
      "date": "2026-07-07",
      "description": "SKU Tracking Service - 25 SKUs × $20.00",
      "amount": 500.00,
      "status": "paid",
      "downloadUrl": "https://..."
    }
  ]
}
```

---

#### `POST /api/attach-payment-method`
Attaches a payment method to an existing Stripe customer.

**Request Body:**
```json
{
  "paymentMethodId": "pm_xxx",
  "customerEmail": "customer@example.com"
}
```

**Response:**
```json
{
  "success": true,
  "paymentMethodId": "pm_xxx",
  "customerId": "cus_xxx",
  "type": "card"
}
```

---

#### `POST /api/update-subscription`
Updates the SKU count on an active subscription with prorated billing.

**Request Body:**
```json
{
  "customerEmail": "customer@example.com",
  "newSKUCount": 50
}
```

**Response:**
```json
{
  "success": true,
  "subscription": {
    "id": "sub_xxx",
    "customerId": "cus_xxx",
    "oldSKUCount": 25,
    "newSKUCount": 50,
    "oldAnnualCost": 500,
    "newAnnualCost": 1000,
    "costDifference": 500,
    "pricePerSKU": 20,
    "status": "active",
    "currentPeriodEnd": "2027-01-07T00:00:00.000Z"
  }
}
```

---

## Database

- **Type:** MariaDB
- **Connection:** `server/db.ts` — uses `withConnection()` and `pingDatabase()`
- **Products Table:** `products` (id, name, category, brand)

## Stripe Integration

- **API Version:** 2023-10-16
- **Product:** "SKU Tracking Service"
- **Price:** $20.00/SKU/year (recurring annual)
- **Trial:** 6 months free
- **Proration:** `always_invoice` on subscription updates

## ⚠️ Security Note

A Stripe test secret key is hardcoded in source files:
- `server/routes/create-subscription.ts`
- `server/routes/get-subscription.ts`
- `server/routes/update-subscription.ts`
- `server/routes/attach-payment-method.ts`

This key (`sk_test_...`) should be moved to environment variables.