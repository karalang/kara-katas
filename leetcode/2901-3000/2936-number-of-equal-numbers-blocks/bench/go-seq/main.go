// LeetCode #2936 bench -- mirror of blocks.kara: from each block's first
// cell, a binary search for its last cell.
package main

import "fmt"

type BigArray struct {
	ends   []int64
	values []int64
}

func fromBlocks(lengths, values []int64) BigArray {
	ends := make([]int64, 0, len(lengths))
	var total int64
	for _, l := range lengths {
		total += l
		ends = append(ends, total)
	}
	return BigArray{ends, append([]int64(nil), values...)}
}

func (a *BigArray) at(index int64) int64 {
	lo, hi := 0, len(a.ends)-1
	for lo < hi {
		mid := (lo + hi) / 2
		if a.ends[mid] > index {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return a.values[lo]
}

func (a *BigArray) size() int64 { return a.ends[len(a.ends)-1] }

func countBlocks(nums *BigArray) int64 {
	n := nums.size()
	var blocks, start int64
	for start < n {
		value := nums.at(start)
		lo, hi := start, n-1
		for lo < hi {
			mid := lo + (hi-lo+1)/2
			if nums.at(mid) == value {
				lo = mid
			} else {
				hi = mid - 1
			}
		}
		blocks++
		start = lo + 1
	}
	return blocks
}

var seed int64 = 2936

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 60, 2
	cases := make([]BigArray, 0, count)
	for c := 0; c < count; c++ {
		lengths := make([]int64, 1000)
		for i := range lengths {
			a := nextRandom()
			b := nextRandom()
			lengths[i] = 1 + (a*32768+b)%1000000000000
		}
		values := make([]int64, 1000)
		for b := range values {
			values[b] = 1 + int64(b)*40000 + nextRandom()
		}
		cases = append(cases, fromBlocks(lengths, values))
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for i := range cases {
			check = (check*31 + countBlocks(&cases[i]) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 1000 blocks, %d rounds: checksum %d\n", count, rounds, check)
}
