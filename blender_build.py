"""Inspect or regenerate the game through the official Blender Lab MCP server."""
import argparse
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent
BLENDER = "/Applications/Blender.app/Contents/MacOS/Blender" if sys.platform == "darwin" else "blender"


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build', action='store_true')
    args = parser.parse_args()
    server = StdioServerParameters(
        command=str(Path(sys.executable).with_name('blender-mcp')),
        args=['--transport', 'stdio'],
        env={'BLENDER_PATH': os.environ.get('BLENDER_PATH', BLENDER)},
    )
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            info = await session.initialize()
            print(info.serverInfo, flush=True)
            tool = 'execute_blender_code_for_cli'
            tools = await session.list_tools()
            assert any(t.name == tool for t in tools.tools)
            code = f'import bpy, sys\nsys.path.insert(0, {str(ROOT)!r})\n'
            if args.build:
                code += 'import campus\ncampus.build()\n'
            code += """
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
result = dict(version=bpy.app.version_string,
              meshes={o.name:len(o.data.polygons) for o in meshes},
              shaded=[o.name for o in meshes if o.data.color_attributes],
              packed=[i.name for i in bpy.data.images if i.packed_file])
"""
            response = await session.call_tool(tool, {
                'blend_file': str(ROOT/'NorthCampus.blend'), 'code': code,
            })
            print(tool, response.structuredContent or response.content)
            if response.isError:
                raise RuntimeError("Blender MCP failed")


if __name__ == '__main__':
    asyncio.run(main())
