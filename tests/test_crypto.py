
from crypto.field import mod_add, mod_sub, mod_mul, mod_div
from crypto.shamir import split, reconstruct
from crypto.vector_codec import encode_vector, decode_vector
from crypto.tally import tally
from crypto.share_auth import sign_share, verify_share

def test_field():
    p = 101
    assert mod_add(80, 30, p) == 9
    assert mod_sub(20, 30, p) == 91
    assert mod_mul(10, 20, p) == 99
    assert mod_div(20, 5, p) == 4
    print("有限域运算测试通过")


def test_shamir():
    p = 101
    secret = 42
    shares = split(secret, 3, 5, p)

    result = reconstruct(
        [shares[0], shares[2], shares[4]], 3, p
    )

    assert result == secret

    try:
        reconstruct(shares[:2], 3, p)
        assert False, "份额不足时应该报错"
    except ValueError:
        pass

    print("Shamir秘密分享测试通过")


def test_vector_codec():
    votes = [12, 30, 8]
    B = 101

    encoded = encode_vector(votes, B)
    decoded = decode_vector(encoded, B, 3)

    assert decoded == votes
    print("向量编码与解码测试通过")


def test_tally():
    votes = [
        [1, 0, 0],
        [0, 1, 0],
        [1, 0, 0],
        [0, 0, 1],
        [0, 1, 0]
    ]

    result = tally(
        votes,
        threshold=3,
        n=5,
        p=2**127 - 1,
        max_voters=100
    )

    assert result == [2, 2, 1]
    print("同态电子计票测试通过")


def test_share_auth():
    p = 101
    share = (1, 8)
    trustee_id = 1
    key = b"trustee_1_secret_key"

    # 生成完整性标签
    tag = sign_share(share, trustee_id, key, p)

    # 原始份额应该验证成功
    assert verify_share(
        share, trustee_id, key, p, tag
    ) is True

    # 修改份额后应该验证失败
    modified_share = (1, 9)

    assert verify_share(
        modified_share, trustee_id, key, p, tag
    ) is False

    print("份额完整性验证测试通过")

if __name__ == "__main__":
    test_field()
    test_shamir()
    test_vector_codec()
    test_tally()
    test_share_auth()
    
    print("\n所有测试全部通过！")
