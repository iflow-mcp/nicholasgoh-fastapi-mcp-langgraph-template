import os
from shared_mcp.tools import mcp

def main():
    transport = os.environ.get("MCP_TRANSPORT", "sse")
    mcp.run(transport=transport)

if __name__ == "__main__":
    main()