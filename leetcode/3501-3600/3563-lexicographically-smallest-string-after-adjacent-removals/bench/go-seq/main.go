// LeetCode #3563 bench -- Go: the
// star arm (deletable-interval table
// plus suffix DP) on 40 random
// strings of length 250 (the
// constraint maximum) over 'a'..'z'
// generated in the loop from the LCG
// (seed 3563): 250 letters per case,
// each draw % 26. Generation is
// inside the timed region; per case
// the deletable table scans a partner
// for each of ~31k even-length
// intervals, so the table dominates.
// The checksum folds in every answer
// as check = (check * 131 + length)
// % 1000000007, then per letter
// check = (check * 131 + (letter -
// 'a' + 1)) % 1000000007.

package main

import "fmt"

func consecutive(x, y int64) bool {
	d := x - y
	if d < 0 {
		d = -d
	}
	return d == 1 || d == 25
}

func lexicographicallySmallestString(s string) string {
	b := []byte(s)
	n := int64(len(b))
	vals := make([]int64, 0, n)
	for i := int64(0); i < n; i++ {
		vals = append(vals, int64(b[i]-'a'))
	}
	w := n + 1
	dele := make([]bool, w*w)
	for i := int64(0); i < w; i++ {
		dele[i*w+i] = true
	}
	for length := int64(2); length <= n; length += 2 {
		for i := int64(0); i+length <= n; i++ {
			j := i + length
			for k := i + 1; k < j; k += 2 {
				if dele[(i+1)*w+k] &&
					dele[(k+1)*w+j] &&
					consecutive(vals[i], vals[k]) {
					dele[i*w+j] = true
					break
				}
			}
		}
	}
	best := make([]string, w)
	for i := n - 1; i >= 0; i-- {
		cur := string(b[i:i+1]) + best[i+1]
		for j := i + 2; j <= n; j += 2 {
			if dele[i*w+j] && best[j] < cur {
				cur = best[j]
			}
		}
		best[i] = cur
	}
	return best[0]
}

func foldCheck(check int64, got string) int64 {
	check = (check*131 + int64(len(got))) % 1000000007
	for i := 0; i < len(got); i++ {
		check = (check*131 +
			int64(got[i]-'a'+1)) % 1000000007
	}
	return check
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3563
	var check int64
	for c := 0; c < 40; c++ {
		out := make([]byte, 0, 250)
		for i := 0; i < 250; i++ {
			out = append(out,
				byte('a'+nextRandom(&seed)%26))
		}
		check = foldCheck(check,
			lexicographicallySmallestString(
				string(out)))
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
