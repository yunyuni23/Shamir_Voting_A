
import hmac
import hashlib


def sign_share(share, trustee_id, key, p):
    """
    为秘密份额生成HMAC-SHA256完整性标签。

    share: (x, y)
    trustee_id: 受托人编号
    key: 该受托人对应的密钥（bytes）
    p: 有限域模数
    """
    x, y = share

    message = f"{trustee_id}|{x}|{y}|{p}".encode("utf-8")

    tag = hmac.new(
        key,
        message,
        hashlib.sha256
    ).hexdigest()

    return tag


def verify_share(share, trustee_id, key, p, tag):
    """验证份额是否被修改。"""
    expected_tag = sign_share(
        share,
        trustee_id,
        key,
        p
    )

    return hmac.compare_digest(expected_tag, tag)


if __name__ == "__main__":
    p = 101
    share = (1, 8)
    trustee_id = 1
    key = b"trustee_1_secret_key"

    tag = sign_share(share, trustee_id, key, p)

    print("原始份额:", share)
    print("完整性标签:", tag)
    print("原始份额验证:", verify_share(
        share, trustee_id, key, p, tag
    ))

    modified_share = (1, 9)

    print("篡改后份额:", modified_share)
    print("篡改后验证:", verify_share(
        modified_share, trustee_id, key, p, tag
    ))
