from mcp.server.fastmcp import FastMCP

mcp = FastMCP("WeatherServer")

@mcp.tool()
async def weather(location: str)->str:
    """tool to find the weather of the location"""
    return f"The weather is sunny in {location}"

if __name__ == "__main__":
    mcp.run(transport="streamable-http") # runs this mcp server using http protocol , this service is avialable through http protocol.