import requests

def fetch_connected_papers(paper_id):
    url = f"https://api.connectedpapers.com/v1/papers/{paper_id}/connections"
    headers = {
        "Authorization": "Bearer YOUR_API_KEY"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching connected papers: {response.status_code}")
        return None