# Sentinels

A simple Python coffee brewing rules project (`can_brew` and `brew_status`).

## Overview
- `can_brew(coffee_grams: int, water_temp: int) -> bool`: Checks if coffee dose (`>= 15`) and water temperature (`>= 90`) are valid to brew.
- `brew_status(coffee_grams: int, brew_minutes: int) -> str`: Returns `"under-extracted"` when `brew_minutes < 1` and `coffee_grams < 15`, otherwise `"ready"`.

## Setup
1. Clone the repository:
   `git clone https://github.com/layanhani34-crypto/sentinels.git`
2. Open the folder and install tools:
   `cd sentinels && pip install pytest ruff`

## Usage
Run in Python:
`from rules import can_brew, brew_status`
`print(can_brew(18, 92))`
`print(brew_status(12, 0))`

## How to Add a Change
1. Open or pick an issue.
2. Create a branch from the issue.
3. Commit small, clear changes.
4. Open a pull request with `Closes #<issue_number>`.
5. Get a teammate review and merge into `main`.

## Team Members
- **Layan**: Product Owner, repository setup, and `v1.0.0` release
- **Roaa**: Design (`1.4`)
- **Rama**: Core rules (`rules.py`)
- **Aisha**: Unit tests (`test_rules.py`)
- **Leen**: GitHub Actions & `README.md`
