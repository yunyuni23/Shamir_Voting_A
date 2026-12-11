
import secrets


def split(secret, threshold, n, p):
    """
    Shamir秘密共享
    secret: 原始秘密
    threshold: 恢复秘密所需的最少份额数
    n: 总份额数
    p: 有限域中的素数
    """

    if not (0 <= secret < p):
        raise ValueError("秘密必须在 0 到 p-1 之间")

    if not (1 <= threshold <= n < p):
        raise ValueError("参数不合法")

    # 生成随机多项式系数
    coefficients = [secret]

    for _ in range(threshold - 1):
        coefficients.append(secrets.randbelow(p))

    shares = []

    # 计算每个人的秘密份额
    for x in range(1, n + 1):
        y = 0

        for coefficient in reversed(coefficients):
            y = (y * x + coefficient) % p

        shares.append((x, y))

    return shares


def reconstruct(shares, threshold, p):
    """
    使用拉格朗日插值恢复秘密
    """

    if len(shares) < threshold:
        raise ValueError("秘密份额不足，无法恢复")

    selected = shares[:]

    xs = [share[0] for share in selected]

    if len(set(xs)) != len(xs):
        raise ValueError("存在重复的份额坐标")

    if any(not (1 <= x < p and 0 <= y < p)
           for x, y in selected):
        raise ValueError("份额数据不合法")

    secret = 0

    for i, (xi, yi) in enumerate(selected):

        numerator = 1
        denominator = 1

        for j, (xj, _) in enumerate(selected):

            if i != j:
                numerator = numerator * (-xj) % p
                denominator = denominator * (xi - xj) % p

        lagrange = (
            numerator * pow(denominator, -1, p)
        ) % p

        secret = (secret + yi * lagrange) % p

    return secret


if __name__ == "__main__":

    # 测试参数
    p = 101
    secret = 42
    threshold = 3
    n = 5

    print("====== Shamir秘密共享测试 ======")

    # 拆分秘密
    shares = split(secret, threshold, n, p)

    print("原始秘密:", secret)
    print("总份额数:", n)
    print("恢复门限:", threshold)

    print("\n生成的秘密份额:")

    for share in shares:
        print(share)

    # 使用3份恢复秘密
    recovered = reconstruct(
        [shares[0], shares[2], shares[4]],
        threshold,
        p
    )

    print("\n使用3份恢复的秘密:", recovered)

    # 测试恢复结果
    print("恢复是否成功:", recovered == secret)

    # 测试不足3份的情况
    print("\n测试不足3份:")

    try:
        reconstruct(shares[:2], threshold, p)
    except ValueError as e:
        print("测试通过:", e)
