// LeetCode #1982 bench: ten arrays of 15 values from -666 to 666, each
// array's 32768 subset sums shuffled, drawn once; then 300 calls of the ★
// arm, each on the sums the checksum so far picks, the values it finds
// folded into the checksum in the order found.

package main

import (
	"fmt"
	"slices"
)

func recoverArray(n int, sums []int64) []int64 {
	// the two smallest sums differ by the smallest magnitude `d` among the
	// values; the sums split into those without that value and those with
	// it, paired off from the smallest up by two pointers over the sorted
	// list. The value is `d` when the half without it still holds a zero,
	// and `-d` otherwise, and the search goes on in the half that does
	cur := slices.Clone(sums)
	slices.Sort(cur)
	answer := []int64{}
	for k := 0; k < n; k++ {
		d := cur[1] - cur[0]
		used := make([]bool, len(cur))
		without := []int64{}
		with := []int64{}
		j := 0
		for i := 0; i < len(cur); i++ {
			if used[i] {
				continue
			}
			used[i] = true
			if j <= i {
				j = i + 1
			}
			for used[j] || cur[j] != cur[i]+d {
				j++
			}
			used[j] = true
			without = append(without, cur[i])
			with = append(with, cur[j])
		}
		if slices.Contains(without, 0) {
			answer = append(answer, d)
			cur = without
		} else {
			answer = append(answer, -d)
			cur = with
		}
	}
	return answer
}

var seed int64 = 1982

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	n := 15
	sets := [][]int64{}
	for s := 0; s < 10; s++ {
		sums := []int64{0}
		for k := 0; k < n; k++ {
			v := nextRandom()%1333 - 666
			more := make([]int64, len(sums))
			for i, x := range sums {
				more[i] = x + v
			}
			sums = append(sums, more...)
		}
		for i := len(sums) - 1; i > 0; i-- {
			j := nextRandom() % int64(i+1)
			sums[i], sums[j] = sums[j], sums[i]
		}
		sets = append(sets, sums)
	}
	var check int64
	for c := 0; c < 300; c++ {
		for _, v := range recoverArray(n, sets[check%10]) {
			check = (check*31 + v + 667) % 1000000007
		}
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
