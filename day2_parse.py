import json
from pathlib import Path


def analyze_response(data: dict) -> dict:
    """分析大模型响应，返回摘要"""
    model = data.get("model", "unknown")
    choices = data.get("choices", [])
    usage = data.get("usage", {})

    if not choices:
        return {"ok": False, "error": "choices 为空"}

    content = choices[0].get("message", {}).get("content", "")
    finish_reason = choices[0].get("finish_reason", "unknown")
    total_tokens = usage.get("total_tokens", 0)

    if finish_reason == "stop":
        status = "正常结束"
    elif finish_reason == "length":
        status = "被截断"
    else:
        status = f"其他状态: {finish_reason}"

    return {
        "ok": True,
        "model": model,
        "status": status,
        "content_len": len(content),
        "total_tokens": total_tokens,
    }


def main():
    data_path = Path("sample_day2.json")
    if not data_path.exists():
        print("缺少 sample_day2.json")
        return

    with data_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    result = analyze_response(data)
    print("分析结果：", result)


if __name__ == "__main__":
    main()