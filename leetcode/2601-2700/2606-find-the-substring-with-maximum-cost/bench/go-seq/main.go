// LeetCode #2606: Find the Substring With Maximum Cost -- the ★ arm in Go,
// benched: the same table and walk, and the same workload as cost.kara.
package main

import "fmt"

func maximumCostSubstring(s, chars string, vals []int64) int64 {
	var value [26]int64
	for i := range value {
		value[i] = int64(i + 1)
	}
	for i := 0; i < len(chars); i++ {
		value[chars[i]-'a'] = vals[i]
	}
	var best, here int64
	for i := 0; i < len(s); i++ {
		here = max(here+value[s[i]-'a'], 0)
		best = max(best, here)
	}
	return best
}

var seed int64 = 2606

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	b := make([]byte, 100000)
	for i := range b {
		b[i] = byte('a' + nextRandom()%26)
	}
	s := string(b)
	var check int64
	for pass := int64(0); pass < 2000; pass++ {
		chars := []byte{}
		vals := []int64{}
		for i := 0; i < 26; i++ {
			if nextRandom()%4 == 0 {
				chars = append(chars, byte('a'+i))
				vals = append(vals, nextRandom()%2001-1000)
			}
		}
		check = (check*31 + maximumCostSubstring(s, string(chars), vals) + pass) % 1000000007
	}
	fmt.Printf("2000 passes over 100000 letters: checksum %d\n", check)
}
