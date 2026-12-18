# Cosmic Portfolio V5 — Full-stack deployment starter

**Start with** [DEPLOY_V5_LANGKAH_DEMI_LANGKAH.md](DEPLOY_V5_LANGKAH_DEMI_LANGKAH.md) for the full Bahasa Indonesia walkthrough.

New in V5:
- `public/assets/deployment-config.js` — list VERIFIED publicly hosted original Laravel sites and optional public model gateway.
- `backend/Dockerfile` and `backend/Dockerfile.gpu` — CPU and CUDA model-serving containers; use real checkpoints and labels.
- `gateway/` — FastAPI public gateway with scoped routes, worker token kept on servers, per-process demo request budget and limited concurrency.
- `deploy/laravel/` and `scripts/prepare_laravel_apps.ps1` — copy PHP/Apache + Vite deployment scaffolds into clones of the actual repos.
- `tests/test_deployment_v5.py` — backend authentication, URL handling, and deployment config checks.

**Truthfulness / important limitation:** Website previews are runnable browser reconstructions; original Laravel sites are NOT deployed in this ZIP. Model API code performs genuine inference only after correct model artifacts are provisioned and worker is running. No live URLs or credentials are fabricated. The user must configure third-party accounts, model hosting, databases, and domain names.

`vercel.json` publishes only `public/`. Secrets in `gateway/` and `backend/` are not public files and do not execute on Vercel static hosting.

Security: The gateway in-process rate limit is a starter for low-traffic demonstrations, **not a substitute for distributed quotas/WAF/CAPTCHA/authorization**. Limit GPU spend and prevent unauthorized use at the gateway/provider level before making the URLs public.
