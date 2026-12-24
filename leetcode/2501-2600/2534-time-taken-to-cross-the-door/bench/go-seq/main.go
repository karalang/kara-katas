// LeetCode #2534 bench -- Go: the star arm (event-driven
// two-queue simulation, head-index queues, idle jump) on 50
// random cases from the LCG: 1..32768 persons each, arrivals
// advancing one second about every fourth person so queues
// build up and both preferences run in long stretches,
// state a coin flip from the same draw.
package main

import "fmt"

func timeTaken(arrival []int64, state []int64) []int64 {
	n := int64(len(arrival))
	ans := make([]int64, n)
	var enter []int64
	var exit []int64
	var enterHead, exitHead int64
	var i, t, pref int64 = 0, 0, 1
	for i < n || enterHead < int64(len(enter)) || exitHead < int64(len(exit)) {
		if enterHead >= int64(len(enter)) && exitHead >= int64(len(exit)) &&
			i < n && arrival[i] > t {
			t = arrival[i]
			pref = 1
		}
		for i < n && arrival[i] <= t {
			if state[i] == 0 {
				enter = append(enter, i)
			} else {
				exit = append(exit, i)
			}
			i++
		}
		chooseEnter := enterHead < int64(len(enter)) &&
			(pref == 0 || exitHead >= int64(len(exit)))
		if chooseEnter {
			ans[enter[enterHead]] = t
			enterHead++
			pref = 0
		} else {
			ans[exit[exitHead]] = t
			exitHead++
			pref = 1
		}
		t++
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2534
	var check int64
	for c := 0; c < 50; c++ {
		n := 1 + nextRandom(&seed)%32768
		var arrival []int64
		var state []int64
		var t int64
		for i := int64(0); i < n; i++ {
			r := nextRandom(&seed)
			if i > 0 && (r/2)%4 == 0 {
				t++
			}
			arrival = append(arrival, t)
			state = append(state, r%2)
		}
		ans := timeTaken(arrival, state)
		for _, v := range ans {
			check = (check*131 + v) % 1000000007
		}
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
