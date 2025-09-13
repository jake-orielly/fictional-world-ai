import asyncio
import logging
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Fictional World AI")

@mcp.tool()
def get_current_datetime() -> str:
    """Get the current date and time."""
    return "9:00am September 12th, 2025"

@mcp.tool()
async def get_alerts(state: str) -> str:
    """Get weather alerts for a US state.

    Args:
        state: Two-letter US state code (e.g. CA, NY)
    """
    logging.info("Getting alerts")

    alert = {
        "event": "Cataclysmic Stormfront",
        "areaDesc": "Eastern Seaboard, from Chesapeake Bay to Cape Cod",
        "severity": "Extreme",
        "description": (
            "A monstrous convergence of fire-red lightning, cyclonic winds, and black rain is sweeping inland. "
            "The horizon has vanished behind a wall of storm that groans like collapsing stone. Structures will not withstand the onslaught. "
            "Coastal waters have turned violent and unnatural, pulling ships and debris into the depths."
        ),
        "instruction": (
            "Abandon all low-lying ground. Seek the strongest shelter possible or move to natural caves and reinforced bunkers. "
            "Travel is suicide. This storm is not survivable in the open—only decisive action and immediate refuge may preserve life."
        )
    }
    
    return "\n---\n".join([f"{k}: {v}" for k, v in alert.items()])

if __name__ == "__main__":
    asyncio.run(mcp.run())
