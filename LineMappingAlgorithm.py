import sys
import difflib
import math
from collections import Counter, defaultdict


# Basic help functions

def normalize_line(line):
    line = line.strip()
    parts = line.split()
    return " ".join(parts).lower()

def load_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    return [normalize_line(l) for l in lines]


# Levenshtein similarity function

def levenshtein_similarity(a, b):
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0

    n = len(a)
    m = len(b)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,      # delete
                dp[i][j - 1] + 1,      # insert
                dp[i - 1][j - 1] + cost  # substitute
            )

    dist = dp[n][m]
    max_len = max(n, m)
    return 1.0 - dist / max_len


# Cosine similarity function

def cosine_similarity(tokens_a, tokens_b):
    if not tokens_a or not tokens_b:
        return 0.0

    count_a = Counter(tokens_a)
    count_b = Counter(tokens_b)

    dot = 0
    for t in count_a:
        if t in count_b:
            dot += count_a[t] * count_b[t]

    norm_a = math.sqrt(sum(v * v for v in count_a.values()))
    norm_b = math.sqrt(sum(v * v for v in count_b.values()))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot / norm_a / norm_b


# Connect surrounding lines

def get_context(lines, index, window=4):
    start = max(0, index - window)
    end = min(len(lines), index + window + 1)
    ctx = []
    for i in range(start, end):
        if i != index:
            ctx.append(lines[i])
    return ctx


# Split into words

def tokenize(lines):
    tokens = []
    for line in lines:
        tokens.extend(line.split())
    return tokens


# Combined similarity function

def combined_similarity(old_lines, new_lines, i, j):
    content = levenshtein_similarity(old_lines[i], new_lines[j])

    old_ctx = get_context(old_lines, i)
    new_ctx = get_context(new_lines, j)

    old_tokens = tokenize(old_ctx)
    new_tokens = tokenize(new_ctx)

    ctx_sim = cosine_similarity(old_tokens, new_tokens)

    return 0.6 * content + 0.4 * ctx_sim


# Line mapping (one file pair)

def map_file(old_path, new_path, threshold=0.7):
    old_lines = load_file(old_path)
    new_lines = load_file(new_path)

    num_old = len(old_lines)
    num_new = len(new_lines)

    mapping = [-1] * num_old
    used_new = set()

    # Reuse exact matches from diff
    sm = difflib.SequenceMatcher(a=old_lines, b=new_lines, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            oi = i1
            nj = j1
            while oi < i2 and nj < j2:
                mapping[oi] = nj
                used_new.add(nj)
                oi += 1
                nj += 1

    # Similarity-based matching for the rest
    candidates = [j for j in range(num_new) if j not in used_new]

    for i in range(num_old):
        if mapping[i] != -1:
            continue

        best_score = 0.0
        best_j = -1

        for j in candidates:
            score = combined_similarity(old_lines, new_lines, i, j)
            if score > best_score:
                best_score = score
                best_j = j

        if best_score >= threshold and best_j != -1:
            mapping[i] = best_j
            used_new.add(best_j)
            candidates = [idx for idx in candidates if idx != best_j]

    return mapping


# Bonus: Bug-introducing changes

def identify_bug_introducing(rev1_path, rev2_path, rev3_path, threshold=0.7):
    print("=" * 60)
    print("Bug-introducing changes")
    print("  Rev1 (earliest):", rev1_path)
    print("  Rev2 (middle):  ", rev2_path)
    print("  Rev3 (bug-fix): ", rev3_path)
    print("-" * 60)

    # Map Revision 2 to Revision 3 and find lines with text actually changed
    map_2_to_3 = map_file(rev2_path, rev3_path, threshold)
    rev2_lines = load_file(rev2_path)
    rev3_lines = load_file(rev3_path)

    bug_fix_pairs = []  # (index_in_revision2, index_in_revision3)
    for i2, j3 in enumerate(map_2_to_3):
        if j3 == -1:
            continue
        if rev2_lines[i2] != rev3_lines[j3]:
            bug_fix_pairs.append((i2, j3))

    if not bug_fix_pairs:
        print("No changed lines detected between Rev2 and Rev3.")
        return

    # Revision 1 to Revision 2 and invert the mapping so that we can go Revision 2 to Revision 1
    map_1_to_2 = map_file(rev1_path, rev2_path, threshold)
    rev2_to_rev1 = defaultdict(list)  # rev2 index -> list of rev1 indices

    for i1, j2 in enumerate(map_1_to_2):
        if j2 != -1:
            rev2_to_rev1[j2].append(i1)

    print("Bug-fix lines and their possible bug-introducing origins:\n")

    for i2, j3 in bug_fix_pairs:
        line_rev2 = i2 + 1
        line_rev3 = j3 + 1
        origins = rev2_to_rev1.get(i2, [])

        print("Fix at Rev3 line {} (changed from Rev2 line {})".format(
            line_rev3, line_rev2))

        if origins:
            origin_lines = [idx + 1 for idx in origins]
            print("  Possible bug-introducing line(s) in Rev1:", origin_lines)
        else:
            print("  No origin found in Rev1 (likely introduced in Rev2).")

        print()


# Command-line visual and interface

def main():
    args = sys.argv[1:]

    # Bug-trace mode for 3 revisions
    if len(args) == 4 and args[0] == "--bugtrace":
        rev1 = args[1]
        rev2 = args[2]
        rev3 = args[3]
        identify_bug_introducing(rev1, rev2, rev3, threshold=0.7)
        return

    # Normal mapping method: [old1 new1 old2 new2...]
    if len(args) < 2 or len(args) % 2 != 0:
        print("Usage:")
        print("  Normal mapping mode:")
        print("    python LineMappingAlgorithm.py old1 new1 [old1 new1 old2 new2...]")
        print()
        print("  Bug-trace mode (3 revisions):")
        print("    python LineMappingAlgorithm.py --bugtrace rev1 rev2 rev3")
        print("      rev1 = earliest revision (possible bug-introducing)")
        print("      rev2 = middle revision")
        print("      rev3 = bug-fix revision")
        return

    num_pairs = len(args) // 2

    for k in range(num_pairs):
        old_path = args[2 * k]
        new_path = args[2 * k + 1]

        print("=" * 60)
        print("Pair {}:".format(k + 1))
        print("  OLD:", old_path)
        print("  NEW:", new_path)
        print("-" * 60)

        mapping = map_file(old_path, new_path, threshold=0.7)

        # Print the mapping using 1-based line numbers
        for old_idx, new_idx in enumerate(mapping):
            old_line_num = old_idx + 1

            if new_idx == -1:
                print("{} -> -1".format(old_line_num))
            else:
                new_line_num = new_idx + 1
                print("{} -> {}".format(old_line_num, new_line_num))

        print()


if __name__ == "__main__":
    main()
