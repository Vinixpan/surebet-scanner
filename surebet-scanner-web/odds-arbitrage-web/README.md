# Surebet Scanner

A browser-based Flask starter for a pre-match odds scanner. It is configured for Stake and Betify as the intended bookmakers and all sports.

## Deploy
1. Push this repository to GitHub.
2. In Render, create a new Blueprint and select this repository (Render reads `render.yaml`).
3. Set `ODDSPAPI_API_KEY` in the Render environment settings. Use a newly rotated key; do not commit it.
4. Deploy, then open the public `onrender.com` URL.

## Important
This is a deployment-ready starter, not yet a validated arbitrage engine. The `/api/scan` route intentionally returns raw OddsPapi responses because the exact v4 response schema, bookmaker identifiers, market coverage and account entitlements must be confirmed against the API documentation before calculating surebets. Do not treat raw data as betting recommendations.
