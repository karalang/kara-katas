// LeetCode #3138 -- the ★ arm in Go: the divisors of n tried from the
// smallest, every block's letter counts compared with the first block's.
package main

import "fmt"

func minAnagramLength(s string) int64 {
	n := len(s)
	for length := 1; length <= n; length++ {
		if n%length != 0 {
			continue
		}
		var first [26]int64
		for i := 0; i < length; i++ {
			first[s[i]-'a']++
		}
		fits := true
		for start := length; fits && start < n; start += length {
			var block [26]int64
			for i := start; i < start+length; i++ {
				block[s[i]-'a']++
			}
			fits = block == first
		}
		if fits {
			return int64(length)
		}
	}
	return int64(n)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func anagrams(length, copies int, letters int64, seed *int64) string {
	t := make([]byte, length)
	for i := range t {
		t[i] = byte(97 + nextRandom(seed)%letters)
	}
	out := make([]byte, 0, length*copies)
	copyOf := make([]byte, length)
	for c := 0; c < copies; c++ {
		copy(copyOf, t)
		for i := length - 1; i >= 1; i-- {
			j := nextRandom(seed) % int64(i+1)
			copyOf[i], copyOf[j] = copyOf[j], copyOf[i]
		}
		out = append(out, copyOf...)
	}
	return string(out)
}

func main() {
	lengths := []int{1, 2, 4, 5, 8, 10, 20, 25, 40, 100, 1000, 50000}
	seed := int64(3138)
	strs := make([]string, len(lengths))
	for k, length := range lengths {
		strs[k] = anagrams(length, 100000/length, 3, &seed)
	}
	check := int64(0)
	for r := 0; r < 30; r++ {
		for _, s := range strs {
			check = (check*31 + minAnagramLength(s)) % 1000000007
		}
	}
	fmt.Printf("12 strings of 100000 letters, 30 rounds: checksum %d\n", check)
}
