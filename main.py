import os, json, argparse
from dotenv import load_dotenv
from pymstodo import ToDoConnection

load_dotenv()
CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
TOKEN_FILE = os.getenv('TOKEN_FILE', 'token.json')
DEFAULT_LIST = os.getenv('DEFAULT_LIST')

def save_token(t):
    with open(TOKEN_FILE, 'w', encoding='utf-8') as f:
        json.dump(t, f)

def load_token():
    try:
        with open(TOKEN_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None

def auth():
    if not CLIENT_ID or not CLIENT_SECRET:
        raise SystemExit('Set CLIENT_ID and CLIENT_SECRET in .env')
    url = ToDoConnection.get_auth_url(CLIENT_ID)
    print('Open and authorize:\n', url)
    resp = input('Paste full redirect URL: ')
    token = ToDoConnection.get_token(CLIENT_ID, CLIENT_SECRET, resp)
    save_token(token)
    print('Saved token to', TOKEN_FILE)

def create(title):
    token = load_token()
    if not token: raise SystemExit('No token found — run auth')
    if not title:
        title = input('Title: ').strip()
        if not title:
            raise SystemExit('Title is required')
    conn = ToDoConnection(CLIENT_ID, CLIENT_SECRET, token)
    lists = conn.get_lists()
    # DEFAULT_LIST is required: prefer id match, else match by displayName
    if not DEFAULT_LIST:
        raise SystemExit('DEFAULT_LIST must be set in .env')
    lst = next((l for l in lists if l.list_id == DEFAULT_LIST), None)
    if not lst:
        lst = next((l for l in lists if l.displayName.lower() == DEFAULT_LIST.lower()), None)
    if not lst:
        raise SystemExit(f'DEFAULT_LIST "{DEFAULT_LIST}" not found')
    task = conn.create_task(title, lst.list_id)
    print(task.task_id)

def print_lists():
    token = load_token()
    if not token: raise SystemExit('No token found — run auth')
    conn = ToDoConnection(CLIENT_ID, CLIENT_SECRET, token)
    for l in conn.get_lists():
        print(f'{l.list_id}\t{l.displayName}')

if __name__=='__main__':
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest='cmd', required=True)
    sp.add_parser('auth')
    sp.add_parser('lists', help='Print all lists with their id')
    pc = sp.add_parser('create')
    # Accept title as a positional (optional) argument so invocation can be:
    # `python main.py create newItem` or `python main.py create --title "newItem"`
    pc.add_argument('title', nargs='?', help='Title of the task (optional; will prompt if omitted)')
    a = p.parse_args()
    if a.cmd=='auth':
        auth()
    elif a.cmd=='lists':
        print_lists()
    else:
        create(a.title)
