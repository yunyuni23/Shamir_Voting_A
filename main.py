
from crypto.tally import tally


def main():
    # 三名候选人，五张测试选票
    votes = [
        [1, 0, 0],
        [0, 1, 0],
        [1, 0, 0],
        [0, 0, 1],
        [0, 1, 0]
    ]

    # 密码学参数
    p = 2**127 - 1
    threshold = 3
    n = 5
    max_voters = 100

    print("=" * 45)
    print("Shamir同态电子投票系统")
    print("=" * 45)

    print("选票数量：", len(votes))
    print("候选人数：", len(votes[0]))
    print("计票受托人数量：", n)
    print("秘密恢复门限：", threshold)

    result = tally(
        votes,
        threshold,
        n,
        p,
        max_voters
    )

    print("\n最终计票结果：")

    for i, count in enumerate(result):
        print(f"候选人{i + 1}：{count}票")

    print("总票数：", sum(result))
    print("\n计票完成！")


if __name__ == "__main__":
    main()
