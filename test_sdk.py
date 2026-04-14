"""Test du SDK Cauris contre l'API locale."""

import cauris

# Config — pointe vers l'API locale
cauris.api_key = "ck_test_135d812ffec845520611a57abc72309285c724a039be0aad"
cauris.base_url = "http://localhost:8080"

# 1. Initier un paiement
print("=== Charge.create ===")
charge = cauris.Charge.create(
    amount=500,
    phone="237690407052",
    currency="XAF",
)
print(f"ID:     {charge.id}")
print(f"Status: {charge.status}")
print(f"URL:    {charge.payment_url}")

# 2. Récupérer le paiement
print("\n=== Charge.retrieve ===")
same_charge = cauris.Charge.retrieve(charge.id)
print(f"ID:     {same_charge.id}")
print(f"Status: {same_charge.status}")

print("\nSDK Python OK!")
