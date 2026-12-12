
from crypto.core import setup
from crypto.tally import tally


def main():
    # 五张模拟选票，四位候选人
    votes = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 1, 0],
        [0, 1, 0, 0],
    ]

    # 与 interface.md 保持一致的公共参数
    params = setup(
        t=3,
        n=5,
        k=4,
        B=100000
    )

    print("=" * 45)
    print("Shamir 同态电子投票系统")
    print("=" * 45)

    print("选票数量：", len(votes))
    print("候选人数：", params.k)
    print("计票受托人数：", params.n)
    print("秘密恢复门限：", params.t)

    # 执行同态计票
    result = tally(votes, params)

    print("\n最终计票结果")
    print("-" * 30)

    for i, count in enumerate(result):
        print(f"候选人{i + 1}：{count}票")

    print("-" * 30)
    print("总票数：", sum(result))
    print("计票完成！")


if __name__ == "__main__":
    main()
