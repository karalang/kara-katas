// LeetCode #3043 -- the bench twin of prefix.kara in Go.
package main

import "fmt"

func digitCount(x int64) int64 {
	count := int64(0)
	for x > 0 {
		x /= 10
		count++
	}
	return count
}

func longestCommonPrefix(arr1, arr2 []int64) int64 {
	prefixes := make(map[int64]struct{})
	for _, x := range arr1 {
		for p := x; p > 0; p /= 10 {
			prefixes[p] = struct{}{}
		}
	}
	best := int64(0)
	for _, y := range arr2 {
		p := y
		for p > 0 {
			if _, ok := prefixes[p]; ok {
				break
			}
			p /= 10
		}
		if c := digitCount(p); c > best {
			best = c
		}
	}
	return best
}

var seed int64 = 3043

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomList(size int) []int64 {
	list := make([]int64, 0, size)
	for i := 0; i < size; i++ {
		length := 5 + nextRandom()%4
		x := int64(0)
		for k := int64(0); k < length; k++ {
			x = x*10 + 1 + nextRandom()%9
		}
		list = append(list, x)
	}
	return list
}

func main() {
	count, size, rounds := 10, 50000, 5
	cases := make([][2][]int64, 0, count)
	for i := 0; i < count; i++ {
		arr1 := randomList(size)
		arr2 := randomList(size)
		cases = append(cases, [2][]int64{arr1, arr2})
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, c := range cases {
			check = (check*31 + longestCommonPrefix(c[0], c[1]) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d numbers a side, %d rounds: checksum %d\n", count, size, rounds, check)
}
