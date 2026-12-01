# Clean Recipe — Full Website + Lifetime Unlock

A complete website and web app for Clean Recipe, with a landing page, the recipe importer, and a Stripe-powered lifetime unlock ($9).

## What’s included
- Landing page (`/`)
- Recipe app (`/app`) — import, categories, ratings, cost per meal, meal planner
- Pricing page (`/pricing`)
- Stripe Checkout integration for one-time lifetime unlock
- Success page after payment

## Quick start (local)
```bash
cd clean-recipe-pwa
pip install flask recipe-scrapers stripe python-dotenv
python app.py
```
Open http://localhost:5000

## Enable real payments (Stripe)
1. Create a free account at [stripe.com](https://stripe.com).
2. In the Stripe Dashboard:
   - Create a Product called “Clean Recipe Lifetime Unlock”.
   - Add a one-time Price of $9.00.
   - Copy the **Price ID** (starts with `price_`).
3. Get your API keys (Developers → API keys):
   - Publishable key (`pk_test_...` or `pk_live_...`)
   - Secret key (`sk_test_...` or `sk_live_...`)
4. Create a `.env` file in the project folder:

```env
STRIPE_SECRET_KEY=sk_test_your_key_here
STRIPE_PUBLISHABLE_KEY=pk_test_your_key_here
STRIPE_PRICE_ID=price_your_price_id_here
DOMAIN=http://localhost:5000
SECRET_KEY=some-random-long-string
```

5. Restart the app. The “Unlock for $9” button will now work.

### After payment
- Stripe redirects to `/success`.
- In production you should verify the Checkout Session with Stripe and then mark the user as unlocked (e.g. set a cookie or license key).
- Money is deposited into the bank account you linked in Stripe (usually 2–7 days).

## Deploying
You can deploy this Flask app to:
- Railway
- Render
- Fly.io
- A simple VPS (DigitalOcean, Hetzner, etc.)

Set the same environment variables in your host’s dashboard.

## Notes
- Free tier works immediately (import + limited features).
- Lifetime unlock is the paid path.
- All recipe data is stored locally on the server in `data/recipes.json` for the demo. For production, move to a real database and per-user storage.
- The app is a Progressive Web App — users can install it on their phone from the browser.

## Next improvements you may want
- Proper user accounts or license-key system after payment
- Move recipe storage to a database (SQLite / Postgres)
- Generate a unique license key that unlocks features across devices
- Add a privacy policy and terms page
