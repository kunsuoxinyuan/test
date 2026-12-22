import json
from pathlib import Path

def main():
    data_path = Path("sample.json")
    if not data_path.exists():
        print("sample.json 不存在，请先创建")
        return

    with data_path.open("r",encoding="utf-8") as f:
        data = json.load(f)

    #假设 JSON 结构是模拟大模型返回
    print("模型：",data.get("model"))
    print("回答：",data["choices"][0]["message"]["content"])

    #遍历列表
    for item in  data.get("choices",[]):
        print("finnish_reason",item.get("finish_reason"))

    if __name__ == "__main__" :
         main()

