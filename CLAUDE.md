# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

CLI tools for managing Huawei AppGallery phased release workflows via the Huawei Connect Publishing API v2. All scripts authenticate with OAuth2 client credentials, then call the phased-release endpoint.

## Setup

```bash
pip install -r requirements.txt
```

Credentials go in `config/config.yaml` (client_id, client_secret, app_id). Never commit real values.

## Running Scripts

```bash
# Set phased release to 100% (full release)
python scripts/full_release.py

# Set a specific rollout percentage
python scripts/update_percentage.py --percentage 25

# Schedule a release time
python scripts/set_release_time.py --release-time "2024-01-15T10:00:00+0300"
```

## Architecture

- `common/huawei_auth.py` — shared OAuth2 token retrieval (client credentials grant). All scripts import `get_token` from here.
- `scripts/` — each script is a standalone CLI entry point that loads config, gets a token, and makes one API call. They share the same pattern: `load_config()` → `get_token()` → API call → exit.
- `config/config.yaml` — single config file for credentials and app ID.

All API calls target `connect-api.cloud.huawei.com/api/publish/v2/phased-release` with `Authorization: Bearer <token>` and `client_id` in headers.

## Language

The codebase mixes Turkish (README, some log messages) and English. Follow existing conventions per file.
