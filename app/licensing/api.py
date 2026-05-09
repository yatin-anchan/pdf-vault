import requests

API_URL = "https://gspimpyfsgqbfbdczbay.functions.supabase.co/validate-license"

SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImdzcGltcHlmc2dxYmZiZGN6YmF5Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzgzMTc0MTcsImV4cCI6MjA5Mzg5MzQxN30.sC4wyE9BkeeDQN86v4_CVnnDYHAfyPD7zHxakP_TPuQ"


def validate_license(email, activation_code, device_id):

    payload = {
        "email": email,
        "activation_code": activation_code,
        "device_id": device_id
    }

    headers = {
        "Content-Type": "application/json",
        "apikey": SUPABASE_ANON_KEY,
        "Authorization": f"Bearer {SUPABASE_ANON_KEY}"
    }

    try:

        response = requests.post(
            API_URL,
            json=payload,
            headers=headers,
            timeout=10
        )

        print("STATUS:", response.status_code)
        print("RAW RESPONSE:", response.text)

        if response.status_code != 200:

            return {
                "success": False,
                "message": f"Server Error ({response.status_code})"
            }

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }