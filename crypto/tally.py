
from .core import (
    setup,
    split,
    add_shares,
    reconstruct,
    encode_vector,
    decode_vector,
)


def tally(votes, params):
    """
    使用Shamir秘密共享和同态加法完成电子计票。

    votes: 每张选票的候选人向量，例如 [1, 0, 0, 0]
    params: setup() 返回的公共参数

    返回: 每位候选人的最终票数
    """

    if not votes:
        raise ValueError("选票不能为空")

    if len(votes) >= params.B:
        raise ValueError("选票数量必须小于编码基数B")

    # 检查每张选票
    for vote in votes:
        if len(vote) != params.k:
            raise ValueError("选票向量长度必须等于候选人数K")

        if any(value not in (0, 1) for value in vote):
            raise ValueError("每个候选人的投票值只能是0或1")

        if sum(vote) != 1:
            raise ValueError("每张选票必须且只能选择一位候选人")

    # 每张选票分别编码并进行Shamir秘密分享
    all_shares = []

    for vote in votes:
        encoded = encode_vector(vote, params.B)

        shares = split(
            encoded,
            params.t,
            params.n,
            params.p
        )

        all_shares.append(shares)

    # 对每个受托人的份额进行同态加法
    aggregated_shares = []

    for trustee_index in range(params.n):
        x = trustee_index + 1
        total_share = (x, 0)

        for ballot_shares in all_shares:
            total_share = add_shares(
                total_share,
                ballot_shares[trustee_index],
                params.p
            )

        aggregated_shares.append(total_share)

    # 只需要达到门限的份额即可恢复总编码值
    total_encoded = reconstruct(
        aggregated_shares[:params.t],
        params.t,
        params.p
    )

    # 解码得到各候选人的票数
    counts = decode_vector(
        total_encoded,
        params.B,
        params.k
    )

    return counts


if __name__ == "__main__":
    # 使用接口契约中的统一参数
    params = setup(
        t=3,
        n=5,
        k=4,
        B=100000
    )

    votes = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 1, 0],
        [0, 1, 0, 0],
    ]

    result = tally(votes, params)

    print("Shamir同态电子计票测试")
    print("选票数量：", len(votes))
    print("候选人数：", params.k)
    print("受托人数：", params.n)
    print("秘密恢复门限：", params.t)
    print("最终计票结果：", result)
    print("总票数：", sum(result))
    print("计票是否正确：", result == [2, 2, 1, 0])
