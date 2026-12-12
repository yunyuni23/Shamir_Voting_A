
import time

from crypto.core import (
    setup,
    split,
    add_shares,
    reconstruct,
    encode_vector,
    decode_vector,
)


def benchmark_vector(votes, params):
    """向量编码方案：每张选票只分享一个整数。"""
    start = time.perf_counter()

    aggregated = [(x, 0) for x in range(1, params.n + 1)]

    for vote in votes:
        secret = encode_vector(vote, params.B)
        shares = split(secret, params.t, params.n, params.p)

        for i in range(params.n):
            aggregated[i] = add_shares(
                aggregated[i],
                shares[i],
                params.p
            )

    total = reconstruct(
        aggregated[:params.t],
        params.t,
        params.p
    )

    result = decode_vector(total, params.B, params.k)

    elapsed = time.perf_counter() - start
    return result, elapsed, len(votes) * params.n


def benchmark_separate(votes, params):
    """逐候选人方案：每张选票的每个候选人分别分享。"""
    start = time.perf_counter()

    final_counts = []

    for candidate in range(params.k):
        aggregated = [(x, 0) for x in range(1, params.n + 1)]

        for vote in votes:
            shares = split(
                vote[candidate],
                params.t,
                params.n,
                params.p
            )

            for i in range(params.n):
                aggregated[i] = add_shares(
                    aggregated[i],
                    shares[i],
                    params.p
                )

        count = reconstruct(
            aggregated[:params.t],
            params.t,
            params.p
        )

        final_counts.append(count)

    elapsed = time.perf_counter() - start
    return final_counts, elapsed, len(votes) * params.k * params.n


def run_benchmark(voter_count):
    params = setup(3, 5, 4, 100000)

    if voter_count >= params.B:
        raise ValueError("选票数量必须小于B")

    # 固定生成规则，确保两种方案使用完全相同的选票
    votes = []
    for i in range(voter_count):
        vote = [0, 0, 0, 0]
        vote[i % params.k] = 1
        votes.append(vote)

    separate_result, separate_time, separate_shares = (
        benchmark_separate(votes, params)
    )

    vector_result, vector_time, vector_shares = (
        benchmark_vector(votes, params)
    )

    print(f"\n选票数量：{voter_count}")
    print("逐候选人计票结果：", separate_result)
    print("向量编码计票结果：", vector_result)
    print("结果是否一致：", separate_result == vector_result)

    print(f"逐候选人耗时：{separate_time:.6f} 秒")
    print(f"向量编码耗时：{vector_time:.6f} 秒")

    print("逐候选人份额数量：", separate_shares)
    print("向量编码份额数量：", vector_shares)

    print(
        "份额减少比例：",
        f"{(1 - vector_shares / separate_shares) * 100:.2f}%"
    )


if __name__ == "__main__":
    print("Shamir同态电子投票性能对比")
    print("参数：T=3, N=5, K=4, B=100000")

    run_benchmark(1000)
    run_benchmark(10000)
