// LeetCode #2935 bench -- mirror of xor.kara: the sorted numbers' window
// held in a 20-bit binary trie with counts.
package main

import (
	"fmt"
	"sort"
)

const bits = 20

func maximumStrongPairXor(nums []int64) int64 {
	s := append([]int64(nil), nums...)
	sort.Slice(s, func(a, b int) bool { return s[a] < s[b] })
	child := [][2]int64{{0, 0}}
	count := []int64{0}
	var best int64
	left := 0
	for j := 0; j < len(s); j++ {
		var node int64
		for b := bits - 1; b >= 0; b-- {
			bit := (s[j] >> b) & 1
			if child[node][bit] == 0 {
				child = append(child, [2]int64{0, 0})
				count = append(count, 0)
				child[node][bit] = int64(len(child) - 1)
			}
			node = child[node][bit]
			count[node]++
		}
		for 2*s[left] < s[j] {
			node = 0
			for b := bits - 1; b >= 0; b-- {
				node = child[node][(s[left]>>b)&1]
				count[node]--
			}
			left++
		}
		node = 0
		var got int64
		for b := bits - 1; b >= 0; b-- {
			want := 1 - ((s[j] >> b) & 1)
			next := child[node][want]
			if next != 0 && count[next] > 0 {
				got |= 1 << b
				node = next
			} else {
				node = child[node][1-want]
			}
		}
		if got > best {
			best = got
		}
	}
	return best
}

var seed int64 = 2935

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 40, 2
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, 50000)
		for i := range nums {
			a := nextRandom()
			b := nextRandom()
			nums[i] = 1 + (a*32768+b)%1048575
		}
		cases = append(cases, nums)
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + maximumStrongPairXor(nums) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 50000, %d rounds: checksum %d\n", count, rounds, check)
}
