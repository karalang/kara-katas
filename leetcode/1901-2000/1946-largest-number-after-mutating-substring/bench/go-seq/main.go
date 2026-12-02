// LeetCode #1946 bench: ten strings of 10^5 random digits and ten random
// `change` lists built once, then 300 calls of the ★ arm, each on the
// string and list the checksum so far picks, its answer folded in.
package main

import (
	"fmt"
	"strings"
)

// one pass: the substring opens at the first digit `change` raises and
// closes for good at the first one after it that `change` lowers
func maximumNumber(num string, change []int64) string {
	var out strings.Builder
	out.Grow(len(num))
	opened, closed := false, false
	for i := 0; i < len(num); i++ {
		c := num[i]
		d := int64(c - '0')
		to := change[d]
		if !opened && to > d {
			opened = true
		} else if opened && to < d {
			closed = true
		}
		if opened && !closed {
			out.WriteByte(byte('0' + to))
		} else {
			out.WriteByte(c)
		}
	}
	return out.String()
}

var seed int64 = 1946

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums := make([]string, 0, 10)
	changes := make([][]int64, 0, 10)
	for k := 0; k < 10; k++ {
		b := make([]byte, 100000)
		for i := range b {
			b[i] = byte('0' + nextRandom()%10)
		}
		nums = append(nums, string(b))
		ch := make([]int64, 10)
		for d := range ch {
			ch[d] = nextRandom() % 10
		}
		changes = append(changes, ch)
	}
	var check int64
	for c := 0; c < 300; c++ {
		got := maximumNumber(nums[check%10], changes[check/10%10])
		for i := 0; i < len(got); i++ {
			check = (check*31 + int64(got[i]-'0') + 1) % 1000000007
		}
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
