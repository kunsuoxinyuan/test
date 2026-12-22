status = "completed"

if status == "completed":
    print("任务已完成")
elif status == "running":
    print("任务进行中")
else:
    print("任务失败或未知")

models = ["hy4", "hy4-flash", "hy-3d-3.6"]

for model in models:
    print("模型:", model)

# 遍历字典
price = {"hy4": 0.01, "hy4-flash": 0.002, "hy-3d-3.6": 0.05}

for name, cost in price.items():
    print(f"{name} 价格：{cost} 元/次")

def calc_cost(model_name: str, times: int) -> float:
    """计算某个模型的调用费用"""
    price_table = {
        "hy4": 0.01,
        "hy4-flash": 0.002,
        "hy-3d-3.6": 0.05,
    }
    unit_price = price_table.get(model_name, 0)
    return unit_price * times


total = calc_cost("hy4", 100)
print("100次 hy4 总费用：", total)