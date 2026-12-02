// LeetCode #1869: Longer Contiguous Segments of Ones than Zeros -- the bench
// in Go: the same ★ algorithm and workload as check_zero_ones.kara.
package main

import "fmt"

var seed int64 = 1869

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func checkZeroOnes(s string) bool {
	longest := [2]int64{0, 0}
	var run int64
	var last byte = ' '
	for i := 0; i < len(s); i++ {
		c := s[i]
		if c == last {
			run++
		} else {
			run = 1
		}
		last = c
		digit := 0
		if c == '1' {
			digit = 1
		}
		if run > longest[digit] {
			longest[digit] = run
		}
	}
	return longest[1] > longest[0]
}

func main() {
	strings := make([]string, 0, 1000)
	for k := 0; k < 1000; k++ {
		lean := 1 + nextRandom()%9
		b := make([]byte, 100)
		for i := range b {
			if nextRandom()%10 < lean {
				b[i] = '1'
			} else {
				b[i] = '0'
			}
		}
		strings = append(strings, string(b))
	}
	var check int64
	for call := int64(0); call < 1000000; call++ {
		add := int64(1)
		if checkZeroOnes(strings[(check*7+call)%1000]) {
			add = 2
		}
		check = (check*31 + add) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
