// LeetCode #1963 bench: four strings of 10^6 brackets, half of each in a
// random order, drawn once; then 300 calls of the ★ arm, each on the string
// the checksum so far picks.

package main

import "fmt"

func minSwaps(s string) int64 {
	// brackets matched greedily as they come; the closing ones left
	// unmatched, `m` of them, face `m` unmatched opening ones after them,
	// and one swap of the first such pair fixes two of each
	var open, unmatched int64
	for _, c := range s {
		if c == '[' {
			open++
		} else if open > 0 {
			open--
		} else {
			unmatched++
		}
	}
	return (unmatched + 1) / 2
}

var seed int64 = 1963

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomBrackets(n int64) string {
	c := make([]byte, n)
	for i := int64(0); i < n; i++ {
		if i < n/2 {
			c[i] = '['
		} else {
			c[i] = ']'
		}
	}
	for i := n - 1; i >= 1; i-- {
		j := nextRandom() % (i + 1)
		c[i], c[j] = c[j], c[i]
	}
	return string(c)
}

func main() {
	strings := make([]string, 4)
	for k := range strings {
		strings[k] = randomBrackets(1000000)
	}
	var check int64
	for r := 0; r < 300; r++ {
		m := minSwaps(strings[check%4])
		check = (check*31 + m) % 1000000007
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
