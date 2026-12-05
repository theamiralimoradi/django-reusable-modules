# Merge these settings into your project's settings.py
INSTALLED_APPS += [
    'toolkit.core', 'toolkit.accounts', 'toolkit.payments',
    'toolkit.audit', 'toolkit.notifications',
]
AUTH_USER_MODEL = 'accounts.User'  # set before initial migrations
PAYMENT_GATEWAY = 'mock'
PAYMENT_CALLBACK_URL = 'http://localhost:8000/payments/callback/'
