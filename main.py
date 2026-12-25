import os
import shutil


def main() -> None:
    bot = os.environ.get(
        "MAKEFUN_BOT_DIR", os.path.dirname(os.path.abspath(__file__))
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out, exist_ok=True)
    src = os.path.join(bot, "image.png")
    dst = os.path.join(out, "image.png")
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
