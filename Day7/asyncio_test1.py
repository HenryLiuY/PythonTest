import asyncio

# async def hello():
#     print("Begin hello")
#     await asyncio.sleep(1)
#     print("End hello")
#
# asyncio.run(hello())

async def fetch(url):
    print(f"Fetching {url}")
    await asyncio.sleep(2)
    return f"Data from {url}"

async def main():
    results = await asyncio.gather(
        fetch("url1.com"),
        fetch("url2.com")
    )
    print(results)

asyncio.run(main())