// Bench for LeetCode #3607: the
// star arm on 3 cases generated in
// the loop. Each case has c =
// 20000 stations, 40000
// connections and 100000 queries
// drawn from the LCG seeded 3607
// -- state = (state * 1103515245
// + 12345) % 2147483648, draw =
// state / 65536 -- continuing
// across cases. Each connection
// is [1 + draw % c, 1 + draw % c]
// and each query is
// [1 + draw % 2, 1 + draw % c],
// so about half the queries take
// a station offline and the rest
// ask. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check =
// (check * 131 + ans + 1) %
// 1000000007, the +1 keeping -1
// nonnegative, and prints
// "3 cases: checksum N".

package main

import "fmt"

func starFind(parent []int64,
	 x0 int64) int64 {
	root := x0
	for parent[root] != root {
		root = parent[root]
	}
	x := x0
	for parent[x] != root {
		next := parent[x]
		parent[x] = root
		x = next
	}
	return root
}

func processQueries(c int64,
	connections [][]int64,
	queries [][]int64) []int64 {
	n := c
	if n < 0 {
		n = 0
	}
	parent := make([]int64, n+1)
	for i := range parent {
		parent[i] = int64(i)
	}
	size := make([]int64, n+1)
	for i := range size {
		size[i] = 1
	}
	for _, e := range connections {
		if len(e) < 2 {
			continue
		}
		a, b := e[0], e[1]
		if a < 1 || a > n || b < 1 ||
			b > n || a == b {
			continue
		}
		ra := starFind(parent, a)
		rb := starFind(parent, b)
		if ra == rb {
			continue
		}
		if size[ra] < size[rb] {
			ra, rb = rb, ra
		}
		parent[rb] = ra
		size[ra] += size[rb]
	}
	members := make([][]int64, n+1)
	for x := int64(1); x < n+1; x++ {
		root := starFind(parent, x)
		members[root] = append(
			members[root], x)
	}
	ptr := make([]int64, n+1)
	online := make([]bool, n+1)
	for i := range online {
		online[i] = true
	}
	var ans []int64
	for _, q := range queries {
		if len(q) < 2 {
			continue
		}
		typ, x := q[0], q[1]
		if x < 1 || x > n {
			if typ == 1 {
				ans = append(ans, -1)
			}
			continue
		}
		if typ == 2 {
			online[x] = false
		} else if typ == 1 {
			if online[x] {
				ans = append(ans, x)
			} else {
				root := starFind(parent, x)
				row := members[root]
				for ptr[root] <
					int64(len(row)) &&
					!online[row[ptr[root]]] {
					ptr[root]++
				}
				if ptr[root] <
					int64(len(row)) {
					ans = append(ans,
						row[ptr[root]])
				} else {
					ans = append(ans, -1)
				}
			}
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	c := int64(20000)
	state := int64(3607)
	var check int64
	for tc := 0; tc < 3; tc++ {
		connections := make([][]int64, 0, 40000)
		for i := 0; i < 40000; i++ {
			connections = append(connections,
				[]int64{
					1 + nextRandom(&state)%c,
					1 + nextRandom(&state)%c})
		}
		queries := make([][]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			queries = append(queries,
				[]int64{
					1 + nextRandom(&state)%2,
					1 + nextRandom(&state)%c})
		}
		ans := processQueries(c, connections,
			queries)
		for _, a := range ans {
			check = (check*131 + a + 1) % 1000000007
		}
	}
	fmt.Printf("3 cases: checksum %d\n", check)
}
