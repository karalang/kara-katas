// LeetCode #1980 bench: ten lists of 16 different strings of 16 random
// bits drawn once; then 5 * 10^6 calls of the ★ arm, each on the list the
// checksum so far picks, the answer read as a number into the checksum.
package main

import (
	"fmt"
	"strings"
)

// Cantor's diagonal: the answer's `i`-th bit is the opposite of the `i`-th
// string's `i`-th bit, so it differs from every string in one place at
// least
func findDifferentBinaryString(nums []string) string {
	var answer strings.Builder
	for i := range nums {
		if nums[i][i] == '0' {
			answer.WriteByte('1')
		} else {
			answer.WriteByte('0')
		}
	}
	return answer.String()
}

var seed int64 = 1980

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]string, 10)
	for k := range lists {
		seen := map[string]bool{}
		var list []string
		for len(list) < 16 {
			b := make([]byte, 16)
			for i := range b {
				if nextRandom()%2 == 1 {
					b[i] = '1'
				} else {
					b[i] = '0'
				}
			}
			s := string(b)
			if !seen[s] {
				seen[s] = true
				list = append(list, s)
			}
		}
		lists[k] = list
	}
	var check int64
	for c := 0; c < 5000000; c++ {
		answer := findDifferentBinaryString(lists[check%10])
		var value int64
		for i := 0; i < len(answer); i++ {
			value = value*2 + int64(answer[i]-'0')
		}
		check = (check*31 + value) % 1000000007
	}
	fmt.Printf("5000000 calls: checksum %d\n", check)
}
