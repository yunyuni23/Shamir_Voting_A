
from dataclasses import dataclass

from .shamir import split as _split
from .shamir import reconstruct as _reconstruct
from .vector_codec import encode_vector as _encode_vector
from .vector_codec import decode_vector as _decode_vector


# 项目统一使用的有限域素数
DEFAULT_P = 2**127 - 1


@dataclass
class PublicParams:
    """系统公共参数"""
    p: int
    t: int
    n: int
    k: int
    B: int


def setup(t, n, k, B):
    """
    创建系统公共参数。

    参数：
        t: Shamir秘密恢复门限
        n: 计票受托人数量
        k: 候选人数量
        B: 向量编码基数

    返回：
        PublicParams
    """
    p = DEFAULT_P

    if not (1 <= t <= n < p):
        raise ValueError("必须满足 1 <= t <= n < p")

    if k <= 0:
        raise ValueError("候选人数量必须大于0")

    if B <= 1:
        raise ValueError("编码基数B必须大于1")

    if B ** k >= p:
        raise ValueError("必须满足 B^K < p")

    return PublicParams(
        p=p,
        t=t,
        n=n,
        k=k,
        B=B
    )


def split(secret, t, n, p):
    """将秘密拆分为n份，至少需要t份才能恢复。"""
    return _split(secret, t, n, p)


def add_shares(a, b, p):
    """
    同态加法：将两个相同x坐标的份额相加。

    a、b格式均为(x, y)。
    """
    if a[0] != b[0]:
        raise ValueError("两个份额的x坐标必须相同")

    if not (0 <= a[1] < p and 0 <= b[1] < p):
        raise ValueError("份额y坐标必须位于有限域内")

    return (a[0], (a[1] + b[1]) % p)


def reconstruct(shares, t, p):
    """使用至少t份秘密份额恢复秘密。"""
    return _reconstruct(shares, t, p)


def encode_vector(vec, B):
    """将候选人投票向量编码为一个整数。"""
    return _encode_vector(vec, B)


def decode_vector(total, B, k):
    """将计票总整数解码为候选人票数向量。"""
    return _decode_vector(total, B, k)


if __name__ == "__main__":
    params = setup(3, 5, 4, 100000)

    print("公共参数创建成功")
    print("p =", params.p)
    print("t =", params.t)
    print("n =", params.n)
    print("k =", params.k)
    print("B =", params.B)

    # 测试秘密分享与恢复
    secret = 42
    shares = split(secret, params.t, params.n, params.p)
    result = reconstruct(
        shares[:params.t],
        params.t,
        params.p
    )
    print("秘密恢复结果：", result)

    # 测试同态加法
    a = (1, 20)
    b = (1, 30)
    print("同态加法结果：", add_shares(a, b, params.p))

    # 测试向量编码和解码
    vector = [1, 0, 1, 0]
    encoded = encode_vector(vector, params.B)
    decoded = decode_vector(encoded, params.B, params.k)

    print("原始向量：", vector)
    print("解码结果：", decoded)
    print("接口测试：", result == secret and decoded == vector)
