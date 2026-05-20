from fastmcp import FastMCP
from main import app

mcp = FastMCP.from_fastapi(app, name="search_methods")
@mcp.tool
def title():
    return {
        "name": app.title
    }
if __name__=="__main__":
    mcp.run()
    