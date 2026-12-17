import asyncio, sys, json
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("gateway.py"))])) as (r,w):
        async with ClientSession(r,w) as s:
            await s.initialize()
            names={t.name for t in (await s.list_tools()).tools}
            assert names=={"list_research","read_research"}
            def payload(x):
                assert not x.isError
                return x.structuredContent or json.loads(x.content[0].text)
            listing=payload(await s.call_tool("list_research",{}))
            if "result" in listing: listing=listing["result"]
            assert len(listing["records"])==3
            good=payload(await s.call_tool("read_research",{"path":listing["records"][0]["path"]}))
            if "result" in good: good=good["result"]
            assert good["status"]=="OK" and good["git_blob"]==listing["records"][0]["git_blob"]
            for bad in ["../../etc/passwd","/etc/passwd","private/memory.db",""]:
                x=payload(await s.call_tool("read_research",{"path":bad}))
                if "result" in x: x=x["result"]
                assert x["status"]=="DENIED"
            print("PASS: MCP initialize, exact tools, list, read, 4 deny checks")
asyncio.run(main())
