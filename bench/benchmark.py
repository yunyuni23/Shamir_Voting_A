
import time

from crypto.shamir import split, reconstruct
from crypto.vector_codec import encode_vector, decode_vector
from crypto.tally import tally


P = 2**127 - 1
THRESHOLD = 3
N_TRUSTEES = 5
CANDIDATES = 3


def create_votes(number):
    """生成测试选票，每张票只投一名候选人。"""
    votes = []

    for i in range(number):
        vote = [0, 0, 0]
        vote[i % CANDIDATES] = 1
        votes.append(vote)

    return votes


def separate_tally(votes):
    """逐候选人进行Shamir秘密分享和计票。"""
    counts = []

    for candidate in range(CANDIDATES):
        shares_list = []

        for vote in votes:
            shares = split(
                vote[candidate],
                THRESHOLD,
                N_TRUSTEES,
                P
            )
            shares_list.append(shares)

        aggregated = []

        for trustee in range(N_TRUSTEES):
            total_y = sum(
                shares[trustee][1]
                for shares in shares_list
            ) % P

            aggregated.append((trustee + 1, total_y))

        result = reconstruct(
            aggregated[:THRESHOLD],
            THRESHOLD,
            P
        )

        counts.append(result)

    return counts


def run_benchmark(number):
    votes = create_votes(number)

    # 方式一：逐候选人计票
    start = time.perf_counter()
    result1 = separate_tally(votes)
    time1 = time.perf_counter() - start

    # 方式二：向量编码计票
    start = time.perf_counter()
    result2 = tally(
        votes,
        threshold=THRESHOLD,
        n=N_TRUSTEES,
        p=P,
        max_voters=number
    )
    time2 = time.perf_counter() - start

    assert result1 == result2

    # 计算生成的份额数量
    shares1 = number * CANDIDATES * N_TRUSTEES
    shares2 = number * N_TRUSTEES

    print(f"\n选票数量：{number}")
    print(f"计票结果：{result1}")
    print(f"逐候选人计票耗时：{time1:.4f} 秒")
    print(f"向量编码计票耗时：{time2:.4f} 秒")
    print(f"逐候选人份额数量：{shares1}")
    print(f"向量编码份额数量：{shares2}")
    print(f"份额减少比例：{(1-shares2/shares1)*100:.2f}%")


if __name__ == "__main__":
    print("========== Shamir电子投票性能测试 ==========")
    print(f"候选人数：{CANDIDATES}")
    print(f"受托人数：{N_TRUSTEES}")
    print(f"秘密恢复门限：{THRESHOLD}")

    run_benchmark(1000)
    run_benchmark(10000)

    print("\n========== 性能测试完成 ==========")
