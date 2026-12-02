// LeetCode #3146 -- the ★ arm in Go: each letter's place in s noted in
// an array of 26, then t walked once, summing how far each letter moved.
package main

import "fmt"

func findPermutationDifference(s, t []byte) int64 {
	var place [26]int64
	for i, b := range s {
		place[b-'a'] = int64(i)
	}
	total := int64(0)
	for j, b := range t {
		d := place[b-'a'] - int64(j)
		if d < 0 {
			d = -d
		}
		total += d
	}
	return total
}

var seed int64 = 3146

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shuffled(letters []byte) []byte {
	out := append([]byte{}, letters...)
	i := len(out)
	for i > 1 {
		j := nextRandom() % int64(i)
		i--
		out[i], out[j] = out[j], out[i]
	}
	return out
}

func main() {
	all := make([]byte, 26)
	for i := range all {
		all[i] = byte('a' + i)
	}
	type pair struct{ s, t []byte }
	pairs := []pair{}
	for p := 0; p < 10000; p++ {
		s := shuffled(all)
		t := shuffled(all)
		pairs = append(pairs, pair{s, t})
	}
	check := int64(0)
	for r := 0; r < 100; r++ {
		for _, p := range pairs {
			check = (check*31 + findPermutationDifference(p.s, p.t)) % 1000000007
		}
	}
	fmt.Printf("10000 pairs of 26 letters, 100 rounds: checksum %d\n", check)
}
