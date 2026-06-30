from mcp.server.fastmcp import FastMCP
import httpx

mcp = FastMCP("Weather MCP Server")

@mcp.tool()
async def get_weather(city: str) -> str:
    """Get current weather for a city."""
    
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    async with httpx.AsyncClient() as client:
        geo_resp = await client.get(geo_url)
        geo_data = geo_resp.json()
    
    if not geo_data.get("results"):
        return f"City '{city}' not found."
    
    lat = geo_data["results"][0]["latitude"]
    lon = geo_data["results"][0]["longitude"]
    name = geo_data["results"][0]["name"]
    country = geo_data["results"][0]["country"]
    
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,wind_speed_10m,relative_humidity_2m"
        f"&timezone=auto"
    )
    async with httpx.AsyncClient() as client:
        weather_resp = await client.get(weather_url)
        weather_data = weather_resp.json()
    
    current = weather_data["current"]
    temp = current["temperature_2m"]
    wind = current["wind_speed_10m"]
    humidity = current["relative_humidity_2m"]
    
    return (
        f"Weather in {name}, {country}:\n"
        f"Temperature: {temp}°C\n"
        f"Wind Speed: {wind} km/h\n"
        f"Humidity: {humidity}%"
    )

if __name__ == "__main__":
    mcp.run()