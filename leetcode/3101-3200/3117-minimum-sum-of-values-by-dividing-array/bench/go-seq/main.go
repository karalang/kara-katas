// LeetCode #3117 bench -- the ★ arm: a memoized search over (place,
// piece, AND so far), the piece either going on or ending where its AND
// meets the target.
package main

import (
	"fmt"
	"sort"
)

type state struct {
	i, j  int
	soFar int64
}

func best(nums, targets []int64, i, j int, soFar int64, memo map[state]int64) int64 {
	n, m := len(nums), len(targets)
	if j == m {
		if i == n {
			return 0
		}
		return -1
	}
	if i == n {
		return -1
	}
	key := state{i, j, soFar}
	if known, ok := memo[key]; ok {
		return known
	}
	here := soFar & nums[i]
	answer := int64(-1)
	if here&targets[j] == targets[j] {
		if goOn := best(nums, targets, i+1, j, here, memo); goOn != -1 {
			answer = goOn
		}
		if here == targets[j] {
			end := best(nums, targets, i+1, j+1, -1, memo)
			if end != -1 && (answer == -1 || end+nums[i] < answer) {
				answer = end + nums[i]
			}
		}
	}
	memo[key] = answer
	return answer
}

func minimumValueSum(nums, targets []int64) int64 {
	return best(nums, targets, 0, 0, -1, map[state]int64{})
}

var seed int64 = 3117

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

// a split that exists: m pieces cut at random, each piece's AND the
// target, then the array maybe disturbed at one place
func planted(n int64, m int) ([]int64, []int64) {
	nums := make([]int64, n)
	for i := range nums {
		low := nextRandom() % 64
		nums[i] = 1 + low + 64*(nextRandom()%4)
	}
	cuts := []int64{0}
	for len(cuts) < m {
		c := 1 + nextRandom()%(n-1)
		seen := false
		for _, x := range cuts {
			if x == c {
				seen = true
			}
		}
		if !seen {
			cuts = append(cuts, c)
		}
	}
	sort.Slice(cuts, func(a, b int) bool { return cuts[a] < cuts[b] })
	cuts = append(cuts, n)
	targets := make([]int64, m)
	for p := 0; p < m; p++ {
		v := int64(-1)
		for _, x := range nums[cuts[p]:cuts[p+1]] {
			v &= x
		}
		targets[p] = v
	}
	if nextRandom()%4 == 0 {
		at := nextRandom() % n
		nums[at] = nextRandom() % 256
	}
	return nums, targets
}

func main() {
	count, n, m := 48, int64(3000), 10
	// planted splits, a quarter disturbed at one place
	type split struct{ nums, targets []int64 }
	cases := make([]split, 0, count)
	for c := 0; c < count; c++ {
		nums, targets := planted(n, m)
		cases = append(cases, split{nums, targets})
	}
	check := int64(0)
	for _, s := range cases {
		check = (check*31 + minimumValueSum(s.nums, s.targets) + 1) % 1000000007
	}
	fmt.Printf("%d arrays of %d values in %d pieces: checksum %d\n", count, n, m, check)
}
