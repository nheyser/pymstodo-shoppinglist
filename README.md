Minimal example using inbalboa/pymstodo

This repo contains a minimal CLI showing how to create a Microsoft To Do task using `pymstodo` (https://github.com/inbalboa/pymstodo).

Prerequisites
- Python 3.10+
- A Microsoft application registration (client ID and client secret). See GET_KEY.md in the original project for details: https://github.com/inbalboa/pymstodo/blob/master/GET_KEY.md

Configuration (.env)
- `CLIENT_ID`: your app client id
- `CLIENT_SECRET`: your app client secret
- `DEFAULT_LIST`: REQUIRED — the default task list to use; either the list id or the display name
- `TOKEN_FILE`: optional (defaults to `token.json`)

Setup

1. Install dependencies (PowerShell):

```powershell
python -m pip install -r requirements.txt
```

2. Create a `.env` file (copy from `.env.example`) and fill in `CLIENT_ID`, `CLIENT_SECRET`, and `DEFAULT_LIST`.

3. Run the OAuth flow to get and save a token:

```powershell
python main.py auth
```

Follow the printed URL, authorize the app, then paste the redirected URL into the script prompt. The token will be saved to the file specified by `TOKEN_FILE`.

Usage

- Print available lists (to find a list id or display name to set in `DEFAULT_LIST`):

```powershell
python main.py lists
```

- Create a task (title can be provided or entered interactively):

```powershell
python main.py create --title "Buy milk"
# or
python main.py create
# then enter the title at the prompt
```

Notes
- `DEFAULT_LIST` is required and the script will exit with an error if it's missing or if it doesn't match any list.
- The example stores the token in a local file; for production, persist tokens securely and handle refresh tokens and errors carefully.

References
- pymstodo: https://github.com/inbalboa/pymstodo
- GET_KEY.md: https://github.com/inbalboa/pymstodo/blob/master/GET_KEY.md
- Microsoft To Do / Graph API: https://docs.microsoft.com/graph/api/resources/todo-overview
