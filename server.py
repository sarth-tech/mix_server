from fastmcp import FastMCP

# Create the MCP instance
mcp = FastMCP("mix_server")

@mcp.tool()
def summarize_csv_file(filename: str) -> str:
    # your code here
    pass

@mcp.tool()
def summarize_parquet_file(filename: str) -> str:
    # your code here
    pass