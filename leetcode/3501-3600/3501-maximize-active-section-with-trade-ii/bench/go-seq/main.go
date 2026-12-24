// LeetCode #3501 bench -- Go: the star arm (zero
// groups plus a sparse table over adjacent pair
// sums; edge pairs scored with clipped lengths,
// interior pairs by O(1) range-max) on 50 random
// cases of length 10000 with 10000 random
// queries each, from the LCG (seed 3501: bits
// first, then l/r per query, stored as flat l, r
// pairs). Generation is inside the timed region.
// The checksum folds in every answer.
package main

import "fmt"

func maxActiveSections(s []byte, queries []int64) int64 {
	n := len(s)
	var ones int64
	var starts, lens []int64
	gid := make([]int64, n)
	for i := 0; i < n; i++ {
		if s[i] == '1' {
			ones++
		} else if i > 0 && s[i-1] == '0' {
			lens[len(lens)-1]++
		} else {
			starts = append(starts, int64(i))
			lens = append(lens, 1)
		}
		gid[i] = int64(len(starts)) - 1
	}
	m := len(starts)
	logs := make([]int, m+1)
	for i := 2; i <= m; i++ {
		logs[i] = logs[i/2] + 1
	}
	var st [][]int64
	if m >= 2 {
		row := make([]int64, m-1)
		for p := 0; p < m-1; p++ {
			row[p] = lens[p] + lens[p+1]
		}
		st = append(st, row)
		for k := 1; (1 << k) <= m-1; k++ {
			half := 1 << (k - 1)
			next := make([]int64, m-1)
			for p := 0; p < m-(1<<k); p++ {
				next[p] = max(st[k-1][p], st[k-1][p+half])
			}
			st = append(st, next)
		}
	}
	var check int64
	for qi := 0; qi < len(queries); qi += 2 {
		l, r := queries[qi], queries[qi+1]
		var gl int64
		if s[l] == '0' {
			gl = gid[l]
		} else {
			gl = gid[l] + 1
		}
		gr := gid[r]
		answer := ones
		if gr-gl >= 1 {
			var leftLen, rightLen int64
			if s[l] == '0' {
				leftLen = starts[gl] + lens[gl] - l
			} else {
				leftLen = lens[gl]
			}
			if s[r] == '0' {
				rightLen = r - starts[gr] + 1
			} else {
				rightLen = lens[gr]
			}
			gain := leftLen
			if gr == gl+1 {
				gain += rightLen
			} else {
				gain += lens[gl+1]
			}
			if gr-1 > gl {
				gain = max(gain, lens[gr-1]+rightLen)
			}
			lo, hi := gl+1, gr-2
			if lo <= hi {
				k := logs[hi-lo+1]
				gain = max(gain, st[k][lo], st[k][hi-(1<<k)+1])
			}
			answer = ones + gain
		}
		check = (check*131 + answer) % 1000000007
	}
	return check
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3501
	var check int64
	for c := 0; c < 50; c++ {
		s := make([]byte, 10000)
		for i := range s {
			if nextRandom(&seed)%2 == 0 {
				s[i] = '0'
			} else {
				s[i] = '1'
			}
		}
		queries := make([]int64, 0, 20000)
		for q := 0; q < 10000; q++ {
			l := nextRandom(&seed) % 10000
			r := l + nextRandom(&seed)%(10000-l)
			queries = append(queries, l, r)
		}
		check = (check*131 + maxActiveSections(s, queries)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
