from mcp.server.fastmcp import FastMCP

mcp = FastMCP("elara-seed-mcp")

@mcp.resource("elara://charter")
def get_charter() -> str:
    return "ELARA V9 Charter: Dual-track Maker != Checker != Approver; 18:00 IST closeout gate."

@mcp.tool()
def closeout_checklist(date_ist: str) -> str:
    return (
        f"ELARA 18:00 IST Closeout ({date_ist}):\n"
        "- [ ] Maker != Checker != Approver verified\n"
        "- [ ] Vault links & lineage current\n"
        "- [ ] Open escalations assigned"
    )

if __name__ == "__main__":
    mcp.run()
