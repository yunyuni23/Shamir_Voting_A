
def encode_vector(vec, B):
    """
    将投票向量编码成一个整数
    vec: 投票向量，例如 [1, 0, 0]
    B: 编码进制，必须大于每一位的最大值
    """

    if B <= 1:
        raise ValueError("B必须大于1")

    if any(not isinstance(v, int) or v < 0 or v >= B
           for v in vec):
        raise ValueError("向量数据不合法，必须满足 0 <= v < B")

    result = 0

    for i, value in enumerate(vec):
        result += value * (B ** i)

    return result


def decode_vector(total, B, k):
    """
    将整数解码回投票向量
    total: 编码后的整数
    B: 编码进制
    k: 候选人数量
    """

    if total < 0 or B <= 1 or k <= 0:
        raise ValueError("参数不合法")

    result = []

    for _ in range(k):
        total, remainder = divmod(total, B)
        result.append(remainder)

    if total != 0:
        raise ValueError("编码整数超出指定向量长度")

    return result


if __name__ == "__main__":

    print("====== 投票向量编码测试 ======")

    # 三位分别代表三名候选人的票数
    votes = [12, 30, 8]

    # 假设最多有100名选民
    B = 101

    print("原始投票向量:", votes)

    # 编码
    encoded = encode_vector(votes, B)
    print("编码后的整数:", encoded)

    # 解码
    decoded = decode_vector(encoded, B, len(votes))
    print("解码后的向量:", decoded)

    print("编码解码是否成功:", decoded == votes)
