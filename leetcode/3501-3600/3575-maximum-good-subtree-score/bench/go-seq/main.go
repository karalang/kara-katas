// Bench for LeetCode #3575: the star arm on
// 40 cases of n = 500, generated in the
// loop from the LCG (seed 3575, continuing
// across cases): each value combines two
// draws as 1 + (hi * 32768 + lo) % 10000,
// then par[i] is one draw modulo i, a
// random recursive tree. Values are capped
// at four digits on purpose: near 10^9
// almost every value has a repeated digit
// or a nine-digit mask, the DP maps stay
// under a dozen entries, and the bench
// would measure generation rather than
// merging; at four digits the maps grow to
// several hundred entries and the small-to-
// large merges do the work. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got %
// 1000000007) % 1000000007 and prints "40
// cases: checksum N".

package main

import "fmt"

func digitMask(v int64) int64 {
	var m int64
	for v > 0 {
		d := v % 10
		if (m>>d)&1 == 1 {
			return -1
		}
		m |= 1 << d
		v /= 10
	}
	return m
}

type pair struct {
	mask int64
	sum  int64
}

func entriesOf(m map[int64]int64) []pair {
	out := make([]pair, 0, len(m))
	for k, v := range m {
		out = append(out, pair{k, v})
	}
	return out
}

func mergeMaps(base, other map[int64]int64) {
	snap := entriesOf(base)
	others := entriesOf(other)
	for _, a := range snap {
		for _, b := range others {
			if a.mask&b.mask == 0 {
				nm := a.mask | b.mask
				ns := a.sum + b.sum
				if cur, ok := base[nm]; !ok || ns > cur {
					base[nm] = ns
				}
			}
		}
	}
}

func dfs(u int, vals []int64, ch [][]int,
	total *int64) map[int64]int64 {
	base := map[int64]int64{0: 0}
	have := false
	for _, c := range ch[u] {
		child := dfs(c, vals, ch, total)
		if !have {
			base = child
			have = true
		} else if len(child) > len(base) {
			small := base
			base = child
			mergeMaps(base, small)
		} else {
			mergeMaps(base, child)
		}
	}
	m := digitMask(vals[u])
	if m >= 0 {
		for _, a := range entriesOf(base) {
			if a.mask&m == 0 {
				nm := a.mask | m
				ns := a.sum + vals[u]
				if cur, ok := base[nm]; !ok || ns > cur {
					base[nm] = ns
				}
			}
		}
	}
	var best int64
	for _, s := range base {
		if s > best {
			best = s
		}
	}
	*total = (*total + best) % 1000000007
	return base
}

func maxGoodSubtreeScore(vals, par []int64) int64 {
	n := len(vals)
	ch := make([][]int, n)
	for i := 1; i < n; i++ {
		p := int(par[i])
		ch[p] = append(ch[p], i)
	}
	var total int64
	dfs(0, vals, ch, &total)
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3575)
	var check int64
	for c := 0; c < 40; c++ {
		vals := make([]int64, 0, 500)
		for i := 0; i < 500; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			vals = append(vals,
				1+(hi*32768+lo)%10000)
		}
		par := []int64{-1}
		for i := 1; i < 500; i++ {
			par = append(par,
				nextRandom(&seed)%int64(i))
		}
		got := maxGoodSubtreeScore(vals, par)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
