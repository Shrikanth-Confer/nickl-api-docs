# Pyromart-Products — Django REST API Documentation

**Repository:** `pyromartinc/Pyromart-Products`  
**Framework:** Django 4.0.4 + Django REST Framework 3.13.1  
**Database:** MySQL (mysqlclient / PyMySQL)  
**Last Updated:** 2022-06-28  

---

## Overview

Pyromart-Products is a Django application for managing firework products. It provides a small REST API for products, brands, and categories, plus CSV import/export functionality.

## Endpoints

### Django Admin
- `GET /admin/` — Django admin panel

### API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/products/` | List all products |
| GET | `/api/brands/` | List all brands |
| GET | `/api/categories/` | List all categories |

### Admin Functions

| Method | Path | Description |
|--------|------|-------------|
| POST | `/admin/firework/product/import_csv` | Import products from CSV |
| GET | `/admin/firework/product/export_csv` | Export products to CSV |

### Root URL
- `GET /` — Index view (`firework.views.index`)

## Tech Stack

- Django 4.0.4
- Django REST Framework 3.13.1
- django-cors-headers 3.12.0
- mysqlclient 2.1.0
- pandas + numpy (data processing)
- Pillow (image handling)
- boto3 / botocore (AWS integration)