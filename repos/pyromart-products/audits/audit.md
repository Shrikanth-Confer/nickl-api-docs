# Pyromart-Products — Repository Audit

## Overview
- **Repo:** pyromartinc/Pyromart-Products
- **Size:** 636 KB
- **Created:** 2022-06-28
- **API Endpoints:** 3
- **Framework:** Django 4.0.4 + Django REST Framework 3.13.1

## Findings

Django application for managing firework products with a small REST API.

### Endpoints
| Method | Path | View | Description |
|--------|------|------|-------------|
| GET | `/api/products/` | ProductAPI.product_list | List all products |
| GET | `/api/brands/` | BrandAPI.brand_list | List all brands |
| GET | `/api/categories/` | CategoryAPI.category_list | List all categories |

### Admin Functions (non-API)
| Method | Path | Description |
|--------|------|-------------|
| POST | `/admin/firework/product/import_csv` | Import products from CSV |
| GET | `/admin/firework/product/export_csv` | Export products to CSV |
| GET | `/` | Index view |
| GET | `/admin/` | Django admin panel |

### Tech Stack
- Django 4.0.4
- Django REST Framework 3.13.1
- django-cors-headers 3.12.0
- MySQL (mysqlclient 2.1.0 / PyMySQL)
- Pandas + NumPy (data processing)
- Pillow (image handling)
- boto3 / botocore (AWS integration)

### URL Configuration
```python
# pyromart/urls.py
urlpatterns = [
    path('', include('firework.urls')),
    path('admin/', admin.site.urls),
]

# firework/urls.py
urlpatterns = [
    path('', views.index, name='index'),
    path('admin/firework/product/import_csv', products.import_csv),
    path('admin/firework/product/export_csv', products.export_csv),
    path('api/products/', views.ProductAPI.product_list),
    path('api/brands/', views.BrandAPI.brand_list),
    path('api/categories/', views.CategoryAPI.category_list),
]
```

## Verdict
Small Django REST API with 3 list endpoints. All are GET-only (no POST/PUT/DELETE).
