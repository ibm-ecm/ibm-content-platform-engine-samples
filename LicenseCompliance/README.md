# IBM Content Cortex License Compliance script

## Overview

`license.py` helps IBM Content Cortex administrators verify that monthly content operation usage stays within purchased license entitlements.

The script supports two licensing server types:

- **UMS** (Usage Metering Service) for container-based deployments.
- **ILMT** (IBM License Metric Tool) for on-premises deployments.

You can configure multiple servers of either type. The script queries all of them and sums the counts per month before comparing the total with your entitlement.

The script has two subcommands:

- `setup` collects your license counts and licensing server details.
- `validate` queries the servers for a date range and reports compliance.

## Contents

| File or directory | Purpose |
|---|---|
| `license.py` | Command line entry point. Provides the `setup` and `validate` subcommands. |
| `helper_scripts/license/constants.py` | License types, per-license monthly content operation entitlements, UMS mapping ID prefixes, and configuration paths. |
| `helper_scripts/license/setup/` | Code for the interactive `setup` wizard. |
| `helper_scripts/license/validate/` | Code for `validate`: configuration loading, date range prompts, the UMS and ILMT clients, the compliance table, and report output. |
| `requirements.txt` | Python packages required by the script. |

## Prerequisites

- Python 3.12 or later.
- Network access from the machine that runs the script to each UMS or ILMT server.
- Credentials for each licensing server:
  - UMS servers require an API key.
  - ILMT servers require an API token.

## Installation

1. Create and activate a Python virtual environment (recommended):

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install the required Python packages:

   ```bash
   python3 -m pip install --upgrade pip
   python3 -m pip install -r requirements.txt
   ```

3. Verify that the script runs:

   ```bash
   python3 license.py --help
   python3 license.py --version
   ```

> **Important:** Run `license.py` from the `LicenseCompliance` directory. The configuration directory `licensingInfo/` is created and read relative to your current working directory.

## Usage

### 1. setup

Run `setup` once to configure license counts and licensing servers. The interactive wizard collects the number of purchased licenses and the details of each licensing server. It writes two configuration files to the `licensingInfo/` directory:

- `licensingInfo/license.toml` contains the license counts.
- `licensingInfo/servers.toml` contains one section per server, with its URL and a credential placeholder.

```bash
python3 license.py setup
```

To generate placeholder configuration files that you edit manually instead of using the wizard:

```bash
python3 license.py setup --silent
```

> **Note:** After you run `setup`, open `licensingInfo/servers.toml` and replace the `<Required>` placeholder with the real credential before you run `validate`. UMS servers require an `API_KEY`. ILMT servers require an `API_TOKEN`.

### 2. validate

`validate` queries all configured servers for a date range and displays a per-month compliance table. The table shows the content operations used, the monthly entitlement, usage as a percentage, and a status indicator. A summary panel after the table shows the totals and an overall compliance result.

```bash
python3 license.py validate
```

Write a compliance report after validation:

```bash
python3 license.py validate --report pdf
python3 license.py validate --report txt
python3 license.py validate --report pdf:out/report.pdf
```

If you do not give a path, the report is written to `license_report.pdf` or `license_report.txt` in the current directory.

Disable TLS certificate verification for all servers:

```bash
python3 license.py validate --insecure
```

## Key capabilities

- Interactive setup wizard for license counts and server configuration.
- Support for UMS (containers) and ILMT (on-premises) servers. Multiple servers are queried together and their counts are summed per month.
- Per-month compliance table with status indicators:
  - **Within quota**
  - **Near quota** (90% or more of the entitlement is used)
  - **Over quota**
- Optional compliance report output as PDF or plain text through `--report`.
- Per-server private CA certificate support. Place the certificates in `licensingInfo/ssl-certs/server_N/`, where `N` is the server number.
- TLS verification that you can control per server with `TLS_VERIFY` in `servers.toml`, or disable for all servers with `--insecure`.

## Security notes

- `licensingInfo/servers.toml` contains server credentials after you fill it in. Do not commit it or share it. The `.gitignore` file in this directory excludes `licensingInfo*`.
- Use `--insecure` and `TLS_VERIFY = false` only for testing. In production, verify server certificates and add a private CA certificate to `licensingInfo/ssl-certs/server_N/` if your server needs one.

## Troubleshooting

- **`licensingInfo/servers.toml not found` or `licensingInfo/license.toml not found`**: Run `python3 license.py setup` from the directory you run `validate` from.
- **A credential is still `<Required>`**: Edit `licensingInfo/servers.toml` and set `API_KEY` (UMS) or `API_TOKEN` (ILMT).
- **Every month shows as over quota**: All license counts in `license.toml` are 0. Run `python3 license.py setup` to update them.
- **TLS certificate errors**: Add the CA certificate for the server to `licensingInfo/ssl-certs/server_N/`.
- **HTTP errors from a server**: Confirm the URL, and confirm that the API key or token is valid and has access to the usage data.
