avg_diff = lambda l1, l2: sum([abs(x - y) for x, y in zip(l1, l2)]) / len(l1)

no_space = lambda str_list: [s.lstrip() for s in str_list]

remove_line_whitespace = lambda str1: "\n".join([line.strip() for line in str1.split("\n")])

has_dup = lambda l1: len(set(l1)) != len(l1)

flatten = lambda l1: sum(l1, start=[])
