import asyncio
import time


async def make_coffee(name: str) -> str:
    print(f"  bắt đầu pha {name}")
    await asyncio.sleep(1)  # giả lập việc phải chờ 1 giây
    print(f"  xong {name}")
    return name


async def one_by_one(names: list[str]) -> None:
    for name in names:
        await make_coffee(name)  # chờ xong ly này mới sang ly sau


async def all_at_once(names: list[str]) -> None:
    # Bắt đầu tất cả cùng lúc, đợi cả nhóm xong
    await asyncio.gather(*(make_coffee(name) for name in names))


names = ["latte", "espresso", "mocha", "cappuccino", "americano"]

# print("--- Tuần tự ---")
# start = time.perf_counter()
# asyncio.run(one_by_one(names))
# print(f"Mất {time.perf_counter() - start:.2f} giây")

print("\n--- Song song ---")
start = time.perf_counter()
asyncio.run(all_at_once(names))
print(f"Mất {time.perf_counter() - start:.2f} giây")
