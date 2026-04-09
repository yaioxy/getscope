import requests
import sys

def fetch_all_contests():
    all_contests = []
    page = 1
    while True:
        response = requests.get(f"https://audits.sherlock.xyz/api/contests?page={page}")
        data = response.json()
        all_contests.extend(data["items"])
        if not data["has_next"]:
            break
        page += 1
    all_contests.sort(key=lambda x: x["ends_at"], reverse=True)
    return all_contests

def fetch_scope(contest_id, contest_title):
    response = requests.get(f"https://audits.sherlock.xyz/api/contests/{contest_id}")
    data = response.json()

    scope = data.get("scope", [])
    if not scope:
        print("No scope found for this contest.")
        return

    lines = []
    for repo in scope:
        repo_name = repo["repo"].split("/")[1]
        for file in repo["files"]:
            lines.append(f"{repo_name}/{file['name']}")

    with open("scope.txt", "w") as f:
        f.write("\n".join(lines))

    print(f"Saved scope.txt for: {contest_title}")

def list_and_pick(contests):
    active = [c for c in contests if c["status"] in ("CREATED", "ACTIVE")]
    finished = [c for c in contests if c["status"] == "FINISHED"]

    numbered = []

    if active:
        print("\n--- ACTIVE / UPCOMING ---\n")
        for c in active:
            numbered.append(c)
            print(f"  [{len(numbered)}] {c['title']}  |  {c['rewards']} USDC")

    if finished:
        print("\n--- FINISHED ---\n")
        for c in finished[:20]:  # show latest 20 finished
            numbered.append(c)
            print(f"  [{len(numbered)}] {c['title']}  |  {c['rewards']} USDC")

    print()
    choice = input("Pick a number to download its scope: ")

    try:
        index = int(choice) - 1
        contest = numbered[index]
        fetch_scope(contest["id"], contest["title"])
    except (ValueError, IndexError):
        print("Invalid choice.")

def main():
    contests = fetch_all_contests()

    if len(sys.argv) > 1:
        # user typed a contest name directly
        name = " ".join(sys.argv[1:]).lower()
        match = next((c for c in contests if name in c["title"].lower()), None)
        if match:
            fetch_scope(match["id"], match["title"])
        else:
            print(f"No contest found matching: {name}")
    else:
        list_and_pick(contests)

main()
