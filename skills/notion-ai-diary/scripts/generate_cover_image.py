#!/usr/bin/env python3
import argparse
import base64
import json
import os
import sys
import urllib.request


def request_json(url: str, payload: dict, api_key: str) -> dict:
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode("utf-8"))


def download_bytes(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a diary cover image from an OpenAI-compatible API.")
    parser.add_argument("--prompt", required=True, help="Image prompt")
    parser.add_argument("--out", required=True, help="Output image path")
    parser.add_argument("--size", default="1024x1024", help="Image size, default 1024x1024")
    parser.add_argument("--base-url", default=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"), help="API base URL")
    parser.add_argument("--model", default=os.getenv("OPENAI_IMAGE_MODEL"), help="Image model name")
    args = parser.parse_args()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Missing OPENAI_API_KEY.", file=sys.stderr)
        return 2
    if not args.model:
        print("Missing image model. Pass --model or set OPENAI_IMAGE_MODEL.", file=sys.stderr)
        return 3

    payload = {
        "model": args.model,
        "prompt": args.prompt,
        "size": args.size,
    }

    try:
        response = request_json(f"{args.base_url.rstrip('/')}/images/generations", payload, api_key)
    except Exception as exc:
        print(f"Image generation failed: {exc}", file=sys.stderr)
        return 4

    try:
        image = response["data"][0]
    except Exception:
        print(f"Unexpected response: {response}", file=sys.stderr)
        return 5

    if image.get("b64_json"):
        image_bytes = base64.b64decode(image["b64_json"])
    elif image.get("url"):
        image_bytes = download_bytes(image["url"])
    else:
        print(f"No image data in response: {response}", file=sys.stderr)
        return 6

    output_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(image_bytes)

    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
