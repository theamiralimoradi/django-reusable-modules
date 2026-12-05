# Architecture

Each feature is isolated as a Django app. Keep business logic in `services.py`, persistence in `models.py`, HTTP concerns in `views.py`, and provider integrations behind interfaces in `gateways/`.

Suggested future modules: `subscriptions`, `coupons`, `shopping_cart`, `orders`, `inventory`, `shipping`, `reviews`, `search`, `storage`, `reports`, `multi_tenancy`, `webhooks`, `feature_flags`, `rbac`, `support_tickets`.
