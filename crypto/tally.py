
from .shamir import split, reconstruct
from .vector_codec import encode_vector, decode_vector


def tally(votes, threshold, n, p, max_voters):
    """
    Shamir同态加法计票

    votes: 所有选民的投票向量
    threshold: 恢复所需的最少份额数
    n: 计票受托人数量
    p: 有限域素数
    max_voters: 最大选民人数
    """

    if not votes:
        raise ValueError("投票数据不能为空")

    k = len(votes[0])
    B = max_voters + 1

    if B ** k >= p:
        raise ValueError("素数p太小，请更换更大的素数")

    # 验证每张选票
    for vote in votes:
        if len(vote) != k:
            raise ValueError("选票向量长度不一致")

        if any(v not in (0, 1) for v in vote):
            raise ValueError("每个候选人的投票值必须为0或1")

        if sum(vote) != 1:
            raise ValueError("每张选票必须且只能选择一名候选人")

    if len(votes) > max_voters:
        raise ValueError("实际选票数量超过最大选民人数")

    # 每张选票编码并进行秘密共享
    all_shares = []

    for vote in votes:
        encoded = encode_vector(vote, B)
        shares = split(encoded, threshold, n, p)
        all_shares.append(shares)

    # 各受托人分别累加自己收到的份额
    aggregated_shares = []

    for trustee_index in range(n):
        x = trustee_index + 1

        total_y = 0

        for ballot_shares in all_shares:
            total_y = (
                total_y + ballot_shares[trustee_index][1]
            ) % p

        aggregated_shares.append((x, total_y))

    # 使用达到门限的聚合份额恢复总计票结果
    total_encoded = reconstruct(
        aggregated_shares[:threshold],
        threshold,
        p
    )

    # 解码得到每名候选人的总票数
    counts = decode_vector(total_encoded, B, k)

    return counts


if __name__ == "__main__":

    print("====== Shamir同态电子计票测试 ======")

    # 三名候选人，五张选票
    votes = [
        [1, 0, 0],
        [0, 1, 0],
        [1, 0, 0],
        [0, 0, 1],
        [0, 1, 0]
    ]

    # 正式测试使用较大的素数
    p = 2**127 - 1

    threshold = 3
    n = 5
    max_voters = 100

    print("选票数量:", len(votes))
    print("候选人数量:", len(votes[0]))
    print("计票受托人数量:", n)
    print("秘密恢复门限:", threshold)

    # 执行同态计票
    result = tally(
        votes,
        threshold,
        n,
        p,
        max_voters
    )

    print("\n====== 最终计票结果 ======")

    for i, count in enumerate(result):
        print(f"候选人{i + 1}: {count}票")

    print("\n总票数:", sum(result))

    print(
        "计票是否正确:",
        result == [2, 2, 1]
    )
