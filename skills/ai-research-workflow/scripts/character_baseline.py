"""比较两个字符预测模型。只用 Python 标准库，结果打印到终端。"""

import argparse
from collections import Counter
from math import log
from statistics import mean


# 每个词独立计数，首字符没有上文。两个模型都只预测词内的后续字符。
TRAIN = ("aaaa", "ab", "bbbb", "ba")
CASES = {
    "repeat": ("aaa", "bbb", "aab", "bba"),
    "switch": ("aba", "bab", "abb", "baa"),
}
ALPHABET = ("a", "b")


def transitions(words):
    for word in words:
        yield from zip(word, word[1:])


def loss(counts, target):
    """用加一平滑后的概率计算负对数损失，单位为 nat。"""
    return -log((counts[target] + 1) / (sum(counts.values()) + len(ALPHABET)))


def compare(words):
    overall = Counter()
    by_previous = {char: Counter() for char in ALPHABET}
    for previous, target in transitions(TRAIN):
        overall[target] += 1
        by_previous[previous][target] += 1

    # 逐位置配对，保证两种模型的评测分母相同。
    scores = [
        (loss(overall, target), loss(by_previous[previous], target))
        for previous, target in transitions(words)
    ]
    return {
        "positions": len(scores),
        "unigram": mean(base for base, _ in scores),
        "bigram": mean(candidate for _, candidate in scores),
        "better": sum(candidate < base for base, candidate in scores),
        "worse": sum(candidate > base for base, candidate in scores),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=CASES, default="repeat", help="选择评测词表")
    args = parser.parse_args()
    words = CASES[args.case]
    result = compare(words)
    print(f"train={','.join(TRAIN)} case={args.case} eval={','.join(words)}")
    print(f"positions={result['positions']} mean_nll (nats, lower is better)")
    print(f"unigram={result['unigram']:.6f} bigram={result['bigram']:.6f}")
    print(f"bigram_better={result['better']} bigram_worse={result['worse']}")


if __name__ == "__main__":
    main()
