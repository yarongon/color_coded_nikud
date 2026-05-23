import requests

def get_nikud_from_dicta(text: str) -> str:
    """
    Fetch vocalized text (nikud) using the Dicta Nakdan API.
    """
    if not text.strip():
        return text

    url = "https://nakdan-u1-0.loadbalancer.dicta.org.il/api"
    payload = {
        "addmorph":True,
        "keepmetagim":True,
        "keepqq":False,
        "nodageshdefmem":False,
        "patachma":False,
        "task":"nakdan",
        "data":text,
        "useTokenization":True,
        "genre":"modern"
    }    
    
    try:
        response = requests.post(url, json=payload, timeout=10, verify=True)
        response.raise_for_status()
        
        # The Dicta API usually returns the vocalized text directly,
        # or a JSON payload. This gracefully handles both responses.
        try:
            data = response.json()["data"]
            return_list = []
            for datum in data:
                nakdan_info = datum.get("nakdan", {})
                if options := nakdan_info.get("options", []):
                    return_list.append(options[0].get("w"))

            return " ".join(return_list)
        except ValueError:
            return response.text
            
    except Exception as e:
        print(f"Error calling Dicta API: {e}")
        return text  # Provide a fallback returning the original text on failure