// LeetCode #1864: Minimum Number of Swaps to Make the Binary String
// Alternating -- the bench in Go: the same ★ algorithm and workload as
// min_swaps.kara.
package main

import "fmt"

var seed int64 = 1864

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func swapsTo(s string, first byte) int64 {
	var misplacedOnes int64
	for i := 0; i < len(s); i++ {
		want := first
		if i%2 != 0 {
			if first == '0' {
				want = '1'
			} else {
				want = '0'
			}
		}
		if s[i] == '1' && want == '0' {
			misplacedOnes++
		}
	}
	return misplacedOnes
}

func minSwaps(s string) int64 {
	var ones int64
	for i := 0; i < len(s); i++ {
		if s[i] == '1' {
			ones++
		}
	}
	zeros := int64(len(s)) - ones
	d := ones - zeros
	if d > 1 || d < -1 {
		return -1
	}
	if ones > zeros {
		return swapsTo(s, '1')
	}
	if zeros > ones {
		return swapsTo(s, '0')
	}
	return min(swapsTo(s, '0'), swapsTo(s, '1'))
}

func main() {
	strings := make([]string, 0, 100)
	for k := 0; k < 100; k++ {
		chars := make([]byte, 0, 1000)
		for i := 0; i < 500; i++ {
			chars = append(chars, '1')
		}
		for i := 0; i < 500-k%2; i++ {
			chars = append(chars, '0')
		}
		for i := int64(len(chars) - 1); i >= 1; i-- {
			j := nextRandom() % (i + 1)
			chars[i], chars[j] = chars[j], chars[i]
		}
		strings = append(strings, string(chars))
	}
	var check int64
	for call := int64(0); call < 100000; call++ {
		check = (check*31 + minSwaps(strings[(check*7+call)%100]) + 1) % 1000000007
	}
	fmt.Printf("100000 calls: checksum %d\n", check)
}
