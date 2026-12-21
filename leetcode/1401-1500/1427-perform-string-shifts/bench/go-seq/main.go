// LeetCode #1427 bench -- Go: the star arm (net rotation by slicing)
// on 50 rounds of a 100000-char string with 100000 shifts, LCG-drawn.
package main

import "fmt"

func stringShift(s string, shift [][2]int32) string {
	n := int64(len(s))
	if n == 0 {
		return s
	}
	var net int64
	for _, pair := range shift {
		if pair[0] == 0 {
			net += int64(pair[1])
		} else {
			net -= int64(pair[1])
		}
	}
	net = ((net % n) + n) % n
	return s[net:] + s[:net]
}

func main() {
	alphabet := "abcdefghijklmnopqrstuvwxyz"
	var seed int64 = 1427
	var check int64
	for round := 0; round < 50; round++ {
		bytes := make([]byte, 100000)
		for i := range bytes {
			seed = (seed*1103515245 + 12345) % 2147483648
			bytes[i] = alphabet[(seed/65536)%26]
		}
		s := string(bytes)
		shift := make([][2]int32, 100000)
		for i := range shift {
			seed = (seed*1103515245 + 12345) % 2147483648
			shift[i][0] = int32((seed / 65536) % 2)
			seed = (seed*1103515245 + 12345) % 2147483648
			shift[i][1] = int32((seed / 65536) % 1000)
		}
		got := stringShift(s, shift)
		var hash int64
		for _, c := range got {
			hash = (hash*131 + int64(c)) % 1000000007
		}
		check = (check*131 + hash) % 1000000007
	}
	fmt.Printf("50 rounds of 100000 chars and 100000 shifts: checksum %d\n", check)
}
