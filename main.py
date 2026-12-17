# Fastest maze shortest-path solver for the make.fun bounty.
# Bidirectional BFS on a wall-padded byte grid: the padding removes
# every bounds check, one signed distance array serves both searches
# (positive = from S, negative = from E), and the smaller frontier
# is expanded one whole level at a time.
import os


def solve_maze(block):
    lines = block.split(b"\n")
    rows = len(lines)
    cols = len(lines[0])
    # No walls at all: the answer is the Manhattan distance.
    if b"#" not in block:
        sr, sc = divmod(block.find(b"S"), cols + 1)
        gr, gc = divmod(block.find(b"E"), cols + 1)
        return abs(sr - gr) + abs(sc - gc)
    stride = cols + 2
    grid = bytearray(b"#" * stride * (rows + 2))
    s_pos = e_pos = -1
    for r, line in enumerate(lines):
        base = (r + 1) * stride + 1
        grid[base:base + cols] = line
        i = line.find(83)  # S
        if i >= 0:
            s_pos = base + i
        i = line.find(69)  # E
        if i >= 0:
            e_pos = base + i
    dist = [0] * len(grid)
    dist[s_pos] = 1
    dist[e_pos] = -1
    front_s = [s_pos]
    front_e = [e_pos]
    depth_s = 0
    depth_e = 0
    wall = 35  # #
    # Neighbour expansion is unrolled: no tuple is built per cell.
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            depth_s += 1
            mark = depth_s + 1
            nxt = []
            append = nxt.append
            for pos in front_s:
                nb = pos - stride
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d < 0:
                        return depth_s - d - 1
                nb = pos + stride
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d < 0:
                        return depth_s - d - 1
                nb = pos - 1
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d < 0:
                        return depth_s - d - 1
                nb = pos + 1
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d < 0:
                        return depth_s - d - 1
            front_s = nxt
        else:
            depth_e += 1
            mark = -depth_e - 1
            nxt = []
            append = nxt.append
            for pos in front_e:
                nb = pos - stride
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d > 0:
                        return depth_e + d - 1
                nb = pos + stride
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d > 0:
                        return depth_e + d - 1
                nb = pos - 1
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d > 0:
                        return depth_e + d - 1
                nb = pos + 1
                if grid[nb] != wall:
                    d = dist[nb]
                    if d == 0:
                        dist[nb] = mark
                        append(nb)
                    elif d > 0:
                        return depth_e + d - 1
            front_e = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve_maze(block)) for block in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
