import requests

def get_redirect_chain(url):
    try:
        response = requests.get(url, allow_redirects=True, timeout=10)
        chain = [resp.url for resp in response.history]
        chain.append(response.url)
        return chain
    except Exception as e:
        print("Error:", e)
        return []