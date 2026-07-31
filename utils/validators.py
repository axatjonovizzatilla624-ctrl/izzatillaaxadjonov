"""Token validators"""
import aiohttp

async def validate_bot_token(token: str) -> tuple:
    if not token or len(token) < 10:
        return False, "Token too short"
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"https://api.telegram.org/bot{token}/getMe") as response:
                data = await response.json()
                if data.get("ok"):
                    return True, data.get("result", {}).get("username")
                return False, data.get("description", "Invalid token")
    except:
        return False, "Validation error"

