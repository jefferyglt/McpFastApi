import logging
from fastapi import FastAPI
from fastmcp import Context, FastMCP
from fastmcp.server.openapi import RouteMap, MCPType

logger = logging.getLogger('llmcp')

app = FastAPI()
mcp = FastMCP.from_fastapi(app=app)
map_db = {1: 'apple', 2: 'bannael'}


@mcp.tool
async def get_product(product_id: int, ctx: Context):
    """Get a product by ID."""
    logger.info(f'called the tool, receive {product_id}...')
    return map_db[product_id]


# if __name__ == '__main__':
#     mcp.run(transport='http', port=8079)
