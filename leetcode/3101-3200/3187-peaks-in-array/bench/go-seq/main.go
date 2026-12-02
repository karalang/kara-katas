// Mirror of peaks.kara (the ★ arm) and its bench.
package main

import "fmt"

type fenwick struct {
	tree []int64
}

func newFenwick(n int64) *fenwick {
	return &fenwick{tree: make([]int64, n+1)}
}

func (f *fenwick) add(i, delta int64) {
	for k := i + 1; k < int64(len(f.tree)); k += k & -k {
		f.tree[k] += delta
	}
}

// the sum of the flags at 0 .. i - 1
func (f *fenwick) prefix(i int64) int64 {
	var sum int64
	for k := i; k > 0; k -= k & -k {
		sum += f.tree[k]
	}
	return sum
}

func isPeak(nums []int64, i int64) int64 {
	if i > 0 && i < int64(len(nums))-1 && nums[i] > nums[i-1] && nums[i] > nums[i+1] {
		return 1
	}
	return 0
}

func countOfPeaks(given []int64, queries [][3]int64) []int64 {
	nums := append([]int64(nil), given...)
	n := int64(len(nums))
	flags := newFenwick(n)
	for i := int64(0); i < n; i++ {
		flags.add(i, isPeak(nums, i))
	}
	var answers []int64
	for _, query := range queries {
		if query[0] == 1 {
			l, r := query[1], query[2]
			if r-l < 2 {
				answers = append(answers, 0)
			} else {
				answers = append(answers, flags.prefix(r)-flags.prefix(l+1))
			}
		} else {
			i := query[1]
			lo, hi := max(i-1, 0), min(i+1, n-1)
			for j := lo; j <= hi; j++ {
				flags.add(j, -isPeak(nums, j))
			}
			nums[i] = query[2]
			for j := lo; j <= hi; j++ {
				flags.add(j, isPeak(nums, j))
			}
		}
	}
	return answers
}

var seed int64 = 3187

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	type kase struct {
		nums    []int64
		queries [][3]int64
	}
	var cases []kase
	for t := 0; t < 4; t++ {
		nums := make([]int64, 100000)
		for i := range nums {
			r := nextRandom() * 32768
			r += nextRandom()
			nums[i] = 1 + r%100000
		}
		queries := make([][3]int64, 100000)
		for k := range queries {
			if nextRandom()%3 == 0 {
				i := nextRandom() % 100000
				queries[k] = [3]int64{2, i, 1 + nextRandom()%100000}
			} else {
				a := nextRandom() % 100000
				b := nextRandom() % 100000
				queries[k] = [3]int64{1, min(a, b), max(a, b)}
			}
		}
		cases = append(cases, kase{nums, queries})
	}
	var total, check int64
	for round := 0; round < 3; round++ {
		for _, c := range cases {
			for _, a := range countOfPeaks(c.nums, c.queries) {
				total += a
				check = (check*31 + a + 1) % 1000000007
			}
		}
	}
	fmt.Printf("4 arrays of 100000 values and 100000 queries, 3 rounds: count sum %d, checksum %d\n", total, check)
}
