# Deployment gate

Use the existing Coolify stack and retain volumes, database, Redis, environment and domain. Back up PostgreSQL and persistent data first. Keep WEBSOCKET_ENABLED=false and WEBSOCKET_GLOBAL_EVENTS=false. Verify isolation using disposable instances and unique tokens before any production credential is shared. Rollback to the official image reintroduces the known vulnerability; revoke distributed credentials first. No automatic production deployment.
