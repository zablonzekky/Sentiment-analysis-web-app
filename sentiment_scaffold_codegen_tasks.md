# Code Generation Task Plan (Post-Scaffold)

## Objective
Implement all scaffolded files in `sentiment-api/` and `sentiment-ui/` to reproduce and improve the prior Flask-based sentiment workflow in a clean-architecture Django + Angular stack.

## Backend task backlog (sentiment-api)
1. Define Django settings and app registration in `config/settings/base.py`, `dev.py`, `prod.py`.
2. Implement JWT auth domain (`apps/accounts/*`) with register/login/refresh endpoints.
3. Implement sentiment analysis domain (`apps/sentiment/*`) including request/result models, serializers, and service orchestration that calls `ml/pipeline/load_model.py`.
4. Implement ingestion connectors (`apps/ingestion/connectors/*`) for Reddit/Facebook abstraction and service orchestration.
5. Implement analytics domain (`apps/analytics/*`) for Analyst 5-section output schema, distribution aggregation, and PR risk scoring.
6. Add shared cross-cutting concerns in `common/*` (throttling, permissions, exceptions, pagination).
7. Wire all app urls into `config/urls.py` and add `/api/health/` endpoint.
8. Build test coverage for app modules and integration tests in `tests/*`.
9. Complete ML pipeline scripts (`train.py`, `evaluate.py`, `preprocessor.py`, `versioning/model_registry.py`).
10. Finalize packaging/config (`requirements/*.txt`, `pyproject.toml`, `Makefile`, `docker/*`).

## Frontend task backlog (sentiment-ui)
1. Configure Angular workspace (`angular.json`, `tsconfig*.json`, `package.json`, Jest/ESLint configs).
2. Implement core auth and HTTP layers (`core/auth/*`, `core/http/api.service.ts`, interceptor/guard wiring).
3. Implement reusable shared UI primitives/pipes/directives in `shared/*`.
4. Define complete domain interfaces in `models/*` aligned to backend serializers.
5. Implement API consumer services in `services/*`.
6. Implement NgRx store for sentiment flows in `store/*`.
7. Implement layout shell and lazy-loaded feature pages in `features/*` with routing.
8. Implement app bootstrap (`app.component.ts`, `app.config.ts`, `app.routes.ts`, `main.ts`).
9. Add unit and e2e tests in `tests/`.
10. Integrate dashboard/reporting logic equivalent to Flask-era workflows.

## Migration guidance from Flask logic
- Map Flask prediction endpoint to DRF `apps/sentiment/views.py::AnalyseView`.
- Map Flask history/dashboard pages to Angular `features/dashboard` and `features/post-detail`.
- Move model loading from ad hoc scripts into `ml/pipeline/load_model.py` with dependency injection into services.
- Convert Flask form validation to DRF serializer validation.
- Preserve historical CSV ingestion as backend ingestion connectors/tasks.
