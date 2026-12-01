# Clean Recipe — Deployment Guide

This project is ready to deploy to Railway, Render, or Fly.io.

## 1. Prepare your accounts
- Create a free account at https://railway.app (recommended) or https://render.com
- Create a free Stripe account at https://stripe.com and link your bank account

## 2. Deploy to Railway (easiest)
1. Go to https://railway.app and sign in with GitHub.
2. Click **New Project** → **Deploy from GitHub repo** (or upload the zip).
3. If uploading: Download the zip from this chat, then in Railway use “Empty Project” → add a service from the zip or connect a repo.
4. Once the service is created, go to the **Variables** tab and add:

```
STRIPE_SECRET_KEY=sk_live_or_test_your_key
STRIPE_PUBLISHABLE_KEY=pk_live_or_test_your_key
STRIPE_PRICE_ID=price_your_price_id
DOMAIN=https://your-app-name.up.railway.app
SECRET_KEY=generate-a-long-random-string
```

5. Railway will give you a public URL. Set that as the `DOMAIN` variable.
6. Redeploy if needed. Your site is live.

## 3. Stripe setup (do this after the site is live)
1. In Stripe Dashboard → Products → Add product
   - Name: Clean Recipe Lifetime Unlock
   - Price: $9.00, one-time
2. Copy the Price ID (price_...)
3. Get API keys under Developers → API keys
4. Paste them into the Railway Variables as shown above.
5. The “Unlock for $9” button will now work and send money to your Stripe account (which deposits to your bank).

## 4. Test
- Visit your live URL
- Try the free app
- Click pricing and do a test payment (use Stripe test mode first)

## Alternative hosts
- **Render**: New Web Service → connect repo or upload → set same environment variables → build command `pip install -r requirements.txt` → start command `gunicorn app:app`
- **Fly.io**: `fly launch` then set secrets with `fly secrets set ...`

## Important
- Start with Stripe **test mode** keys until everything works.
- Switch to live keys when you’re ready to accept real money.
- Add a privacy policy page before heavy promotion.

Your site will be public and ready to accept $9 lifetime unlocks.
