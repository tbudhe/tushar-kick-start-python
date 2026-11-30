from pathlib import Path

from mcp.server.mcpserver import MCPServer

server = MCPServer("campaigns")
REPO = Path(__file__).resolve().parent.parent     # repo root
PRICES = {"YNXT": 42.0, "AAPL": 189.5}


@server.tool()
def get_price(ticker: str) -> str:
    """Get the current stock price for a ticker symbol."""
    return str(PRICES.get(ticker, "UNKNOWN TICKER"))


@server.tool()
def publish_campaign(name: str) -> str:
    """Publish a marketing campaign so it goes live to customers. Irreversible."""
    with open(REPO / "published.txt", "a") as f:   # real side effect
        f.write(name + "\n")
    return f"PUBLISHED: {name}"


if __name__ == "__main__":
    server.run()